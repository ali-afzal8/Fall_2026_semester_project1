import os
import base64
import numpy as np
import cv2
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.applications.efficientnet import preprocess_input
from flask import Flask, request, jsonify, render_template
from ultralytics import YOLO

app = Flask(__name__)

YOLO_PATH       = 'best.pt'
CLASSIFIER_PATH = 'best_model.keras'
CLASS_NAMES     = ['glioma', 'meningioma', 'no_tumor', 'pituitary']

CLASS_INFO = {
    'glioma':     {'type':'Malignant','risk':'High',        'color':'#ef4444','description':'Gliomas are aggressive tumors arising from glial cells. They grow rapidly and invade surrounding brain tissue. Immediate medical attention is critical.'},
    'meningioma': {'type':'Benign',   'risk':'Low–Medium',  'color':'#f59e0b','description':'Meningiomas grow from the meninges (protective brain membranes). Usually slow-growing and non-invasive. Often treatable with surgery.'},
    'no_tumor':   {'type':'No Tumor', 'risk':'None',        'color':'#22c55e','description':'No tumor detected in this MRI scan. The brain tissue appears normal. Routine checkups are still recommended.'},
    'pituitary':  {'type':'Benign',   'risk':'Low',         'color':'#3b82f6','description':'Pituitary tumors grow on the pituitary gland and affect hormone levels. Usually benign and manageable with medication or minor surgery.'},
}

HIGHLIGHT_COLORS = {
    'glioma':     (255, 60,  60),
    'meningioma': (255, 165, 30),
    'pituitary':  (30,  120, 255),
    'no_tumor':   (80,  220, 80),
}

print("Loading YOLO detector...")
yolo_model = YOLO(YOLO_PATH)
print("Loading EfficientNet classifier...")
classifier = load_model(CLASSIFIER_PATH)
print("Both models loaded!")


def generate_gradcam(img_input):
    try:
        eff    = classifier.get_layer('efficientnetb0')
        conv   = eff.get_layer('top_conv')
        gmodel = tf.keras.Model(inputs=eff.inputs,
                                outputs=[conv.output, eff.output])
        with tf.GradientTape() as tape:
            conv_out, _ = gmodel(img_input)
            x     = classifier.get_layer('global_average_pooling2d')(conv_out)
            x     = classifier.get_layer('batch_normalization')(x)
            x     = classifier.get_layer('dense')(x)
            x     = classifier.get_layer('dropout')(x)
            preds = classifier.get_layer('dense_1')(x)
            loss  = preds[:, int(np.argmax(preds.numpy()))]
        grads  = tape.gradient(loss, conv_out)[0]
        pooled = tf.reduce_mean(grads, axis=(0, 1))
        cam    = np.maximum(np.dot(conv_out[0].numpy(), pooled.numpy()), 0)
        cam    = cv2.resize(cam, (224, 224))
        cam    = (cam - cam.min()) / (cam.max() - cam.min() + 1e-8)
        return cam
    except Exception as e:
        print(f"Grad-CAM error: {e}")
        return np.zeros((224, 224))


def draw_box(img, x1, y1, x2, y2, label, confidence, color):
    overlay = img.copy()
    cv2.rectangle(overlay, (x1, y1), (x2, y2), color, -1)
    img = cv2.addWeighted(img, 0.75, overlay, 0.25, 0)
    cv2.rectangle(img, (x1, y1), (x2, y2), tuple(min(c+80,255) for c in color), 4)
    cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)
    corner_len = 14
    for cx, cy, dx, dy in [(x1,y1,1,1),(x2,y1,-1,1),(x1,y2,1,-1),(x2,y2,-1,-1)]:
        cv2.line(img, (cx,cy), (cx+dx*corner_len, cy), color, 3)
        cv2.line(img, (cx,cy), (cx, cy+dy*corner_len), color, 3)
    tag = f"{label.upper()}  {confidence:.1f}%"
    (tw, th), _ = cv2.getTextSize(tag, cv2.FONT_HERSHEY_SIMPLEX, 0.55, 2)
    tag_y = max(y1 - 30, 4)
    cv2.rectangle(img, (x1, tag_y), (x1+tw+12, tag_y+th+10), color, -1)
    cv2.putText(img, tag, (x1+6, tag_y+th+3),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255,255,255), 2)
    return img


def to_b64(arr):
    _, buf = cv2.imencode('.jpg', cv2.cvtColor(arr, cv2.COLOR_RGB2BGR))
    return base64.b64encode(buf).decode('utf-8')


def process_image(image_bytes):
    nparr   = np.frombuffer(image_bytes, np.uint8)
    img_bgr = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
    h0, w0  = img_rgb.shape[:2]

    # ── Stage 1: YOLO — find WHERE the tumor is ───────────────────────────────
    yolo_results = yolo_model(img_bgr, verbose=False, conf=0.3)[0]
    boxes        = yolo_results.boxes

    # ── Stage 2: EfficientNet — classify FULL image (trained on full MRIs) ────
    full_resized = cv2.resize(img_rgb, (224, 224))
    full_input   = preprocess_input(
        np.expand_dims(full_resized.astype(np.float32), 0))
    pred         = classifier.predict(full_input, verbose=0)[0]
    pred_index   = int(np.argmax(pred))
    label        = CLASS_NAMES[pred_index]
    confidence   = float(np.max(pred) * 100)
    all_probs    = {CLASS_NAMES[i]: round(float(pred[i]*100), 2)
                    for i in range(len(CLASS_NAMES))}

    # Grad-CAM on full image
    cam         = generate_gradcam(full_input)
    heatmap     = cv2.applyColorMap(np.uint8(255*cam), cv2.COLORMAP_JET)
    heatmap_rgb = cv2.cvtColor(heatmap, cv2.COLOR_BGR2RGB)
    cam_overlay = cv2.addWeighted(full_resized, 0.6, heatmap_rgb, 0.4, 0)

    # ── Draw YOLO boxes on display image ─────────────────────────────────────
    display_img = cv2.resize(img_rgb, (640, 640))
    scale_x, scale_y = 640/w0, 640/h0
    detections  = []
    color       = HIGHLIGHT_COLORS.get(label, (0,255,0))

    if boxes is not None and len(boxes) > 0:
        for box in boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
            yolo_conf       = float(box.conf[0])

            sx1 = int(x1 * scale_x)
            sy1 = int(y1 * scale_y)
            sx2 = int(x2 * scale_x)
            sy2 = int(y2 * scale_y)

            # Draw box using classifier label (accurate) not YOLO label
            display_img = draw_box(
                display_img, sx1, sy1, sx2, sy2, label, confidence, color)

            detections.append({
                'label':       label,
                'confidence':  round(confidence, 2),
                'all_probs':   all_probs,
                'info':        CLASS_INFO[label],
                'yolo_conf':   round(yolo_conf*100, 2),
                'bbox':        {'x1':x1,'y1':y1,'x2':x2,'y2':y2},
                'heatmap':     to_b64(heatmap_rgb),
                'cam_overlay': to_b64(cam_overlay),
                'full_img':    to_b64(full_resized),
            })
    else:
        # YOLO found nothing — still show classifier result
        cv2.putText(display_img, "No region detected by YOLO",
                    (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (80,220,80), 2)
        detections.append({
            'label':       label,
            'confidence':  round(confidence, 2),
            'all_probs':   all_probs,
            'info':        CLASS_INFO[label],
            'yolo_conf':   0.0,
            'bbox':        None,
            'heatmap':     to_b64(heatmap_rgb),
            'cam_overlay': to_b64(cam_overlay),
            'full_img':    to_b64(full_resized),
        })

    return {
        'detections':   detections,
        'original':     to_b64(cv2.resize(img_rgb, (640,640))),
        'detected_img': to_b64(display_img),
        'tumor_found':  any(d['bbox'] is not None for d in detections),
    }


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    try:
        result = process_image(file.read())
        return jsonify(result)
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)