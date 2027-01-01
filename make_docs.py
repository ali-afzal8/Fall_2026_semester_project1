from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

def sf(run, name='Times New Roman', size=12):
    run.font.name = name
    try:
        run._element.rPr.rFonts.set(qn('w:eastAsia'), name)
    except:
        pass
    run.font.size = Pt(size)

def h1(doc, t):
    p = doc.add_heading(t, level=1)
    for r in p.runs: sf(r, size=16)
    return p

def h2(doc, t):
    p = doc.add_heading(t, level=2)
    for r in p.runs: sf(r, size=14)
    return p

def p(doc, t, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p = doc.add_paragraph()
    p.alignment = align
    r = p.add_run(t)
    sf(r)
    return p

# SRS
doc = Document()
for _ in range(10): doc.add_paragraph()
p(doc, 'The Islamia University of Bahawalpur', align=WD_ALIGN_PARAGRAPH.CENTER)
for pr in doc.paragraphs[-1].runs: pr.bold=True; sf(pr, size=16)
p(doc, 'Department of Artificial Intelligence', align=WD_ALIGN_PARAGRAPH.CENTER)
for pr in doc.paragraphs[-1].runs: pr.bold=True; sf(pr, size=14)
for _ in range(6): doc.add_paragraph()
p(doc, 'SOFTWARE REQUIREMENTS SPECIFICATION', align=WD_ALIGN_PARAGRAPH.CENTER)
for pr in doc.paragraphs[-1].runs: pr.bold=True; sf(pr, size=16)
p(doc, '(SRS DOCUMENT)', align=WD_ALIGN_PARAGRAPH.CENTER)
for pr in doc.paragraphs[-1].runs: pr.bold=True; sf(pr, size=14)
p(doc, 'for', align=WD_ALIGN_PARAGRAPH.CENTER)
doc.add_paragraph()
p(doc, 'Brain Cancer Detection and Classification System', align=WD_ALIGN_PARAGRAPH.CENTER)
for pr in doc.paragraphs[-1].runs: pr.bold=True; sf(pr, size=16)
doc.add_paragraph()
p(doc, 'By', align=WD_ALIGN_PARAGRAPH.CENTER)
p(doc, 'Student Name(s)', align=WD_ALIGN_PARAGRAPH.CENTER)
p(doc, 'Roll No(s)', align=WD_ALIGN_PARAGRAPH.CENTER)
p(doc, 'Session Spring/Fall 20xx - 20xx', align=WD_ALIGN_PARAGRAPH.CENTER)
doc.add_paragraph()
p(doc, 'Supervisor', align=WD_ALIGN_PARAGRAPH.CENTER)
for pr in doc.paragraphs[-1].runs: pr.bold=True; sf(pr)
p(doc, 'Supervisor Name', align=WD_ALIGN_PARAGRAPH.CENTER)
p(doc, 'Supervisor Designation', align=WD_ALIGN_PARAGRAPH.CENTER)
doc.add_paragraph()
p(doc, 'Bachelor of Science in Artificial Intelligence', align=WD_ALIGN_PARAGRAPH.CENTER)
for pr in doc.paragraphs[-1].runs: pr.bold=True; sf(pr, size=14)
for _ in range(4): doc.add_paragraph()

h1(doc, 'Revision History')
t = doc.add_table(rows=1, cols=4)
h = t.rows[0].cells
for i,x in enumerate(['Version','Date','Author','Description']):
    h[i].text = x
    for pr in h[i].paragraphs:
        for rr in pr.runs: sf(rr); rr.bold=True
for _ in range(3):
    row = t.add_row().cells
    for c in row:
        for pr in c.paragraphs:
            for rr in pr.runs: sf(rr)

doc.add_page_break()
h1(doc, 'Table of Contents')
p(doc, '[TABLE OF CONTENTS]')
p(doc, '(To be auto-generated in MS Word: References > Table of Contents)')
doc.add_page_break()

h1(doc, '1 Introduction')
p(doc, 'Brain tumors are one of the most serious and life-threatening diseases, requiring early and accurate diagnosis. Manual diagnosis of brain tumors from Magnetic Resonance Imaging (MRI) scans is time-consuming, subjective, and prone to human error. This project aims to develop an intelligent web-based system for automated Brain Cancer Detection and Classification using deep learning techniques.')

h2(doc, '1.1 Purpose')
p(doc, 'The purpose of this Software Requirements Specification (SRS) document is to define the functional and non-functional requirements of the Brain Cancer Detection and Classification System. It provides a complete description of the system for developers, testers, and stakeholders.')

h2(doc, '1.2 Scope')
p(doc, 'The Brain Cancer Detection and Classification System is a web-based application that uses a two-stage deep learning pipeline to detect and classify brain tumors from MRI images. It employs YOLO for tumor localization and an EfficientNetB0-based classifier for tumor type classification. The system classifies tumors into four categories: Glioma, Meningioma, Pituitary Tumor, and No Tumor. It also provides visual explainability using Grad-CAM heatmaps.')

h2(doc, '1.3 Definitions, Acronyms and Abbreviations')
for d in ['MRI - Magnetic Resonance Imaging', 'CNN - Convolutional Neural Network', 'YOLO - You Only Look Once', 'AI - Artificial Intelligence', 'SRS - Software Requirements Specification', 'GUI - Graphical User Interface', 'Grad-CAM - Gradient-weighted Class Activation Mapping', 'API - Application Programming Interface']:
    p(doc, d)

doc.add_page_break()
h1(doc, '2 Overall Description')
h2(doc, '2.1 Product Perspective')
p(doc, 'The system is an independent web-based application designed to assist radiologists and medical practitioners in preliminary brain tumor detection and classification. It integrates trained deep learning models (YOLO and EfficientNetB0) into a user-friendly Flask web interface.')

h2(doc, '2.2 Product Functions')
for f in ['Upload MRI scan images in JPG, JPEG, or PNG format.', 'Perform automated tumor localization using YOLO.', 'Classify detected tumors into Glioma, Meningioma, Pituitary, or No Tumor.', 'Display classification confidence scores and class probabilities.', 'Provide Grad-CAM visual explanations highlighting regions of interest.', 'Show tumor type information, risk level, and description.']:
    par = doc.add_paragraph(style='List Bullet')
    r = par.add_run(f); sf(r)

h2(doc, '2.3 User Characteristics')
p(doc, 'The intended users are radiologists, medical students, researchers, and healthcare professionals with basic computer knowledge. No specialized AI expertise is required to use the system.')

h2(doc, '2.4 Constraints')
for c in ['The system requires MRI scan images as input in standard image formats.', 'Model inference requires adequate computational resources.', 'The system is designed for preliminary screening and is not a substitute for professional medical diagnosis.', 'Trained models (best.pt and best_model.keras) must be present in the project directory.']:
    par = doc.add_paragraph(style='List Bullet')
    r = par.add_run(c); sf(r)

doc.add_page_break()
h1(doc, '3 Specific Requirements')
h2(doc, '3.1 Functional Requirements')
t = doc.add_table(rows=1, cols=3)
h = t.rows[0].cells
for i,x in enumerate(['Req ID','Requirement','Description']):
    h[i].text = x
    for pr in h[i].paragraphs:
        for rr in pr.runs: sf(rr); rr.bold=True
for fr in [['FR-01','Image Upload','The system shall allow users to upload MRI images through the web interface.'],['FR-02','Tumor Detection','The system shall use YOLO to detect and localize tumor regions in MRI scans.'],['FR-03','Tumor Classification','The system shall classify tumors using EfficientNetB0 into Glioma, Meningioma, Pituitary, or No Tumor.'],['FR-04','Result Display','The system shall display detected images, classification results, confidence scores, and class probabilities.'],['FR-05','Visual Explanation','The system shall generate and display Grad-CAM heatmaps to explain model predictions.'],['FR-06','Tumor Information','The system shall provide tumor type, risk level, and description for each class.']]:
    row = t.add_row().cells
    for i,v in enumerate(fr):
        row[i].text = v
        for pr in row[i].paragraphs:
            for rr in pr.runs: sf(rr)

h2(doc, '3.2 Non-Functional Requirements')
for n in ['NFR-01 Usability: The interface shall be simple, intuitive, and easy to use.', 'NFR-02 Performance: The system shall provide results efficiently for standard MRI images.', 'NFR-03 Accuracy: The system shall leverage trained deep learning models for reliable predictions.', 'NFR-04 Reliability: The system shall handle invalid inputs and display appropriate error messages.', 'NFR-05 Maintainability: The system shall follow a modular design for easy updates.']:
    par = doc.add_paragraph(style='List Bullet')
    r = par.add_run(n); sf(r)

doc.add_page_break()
h1(doc, '4 System Design Overview')
h2(doc, '4.1 System Architecture')
p(doc, 'The system follows a two-stage pipeline: (1) YOLO-based detection to localize tumor regions, and (2) EfficientNetB0-based classification on MRI images with Grad-CAM for explainability. The Flask framework serves the web interface and prediction API.')

h2(doc, '4.2 Tools and Technologies')
for t2 in ['Programming Language: Python', 'Web Framework: Flask', 'Deep Learning: TensorFlow/Keras, Ultralytics YOLO', 'Computer Vision: OpenCV', 'Frontend: HTML, CSS, JavaScript', 'Libraries: NumPy, Pillow, scikit-learn']:
    par = doc.add_paragraph(style='List Bullet')
    r = par.add_run(t2); sf(r)

doc.add_page_break()
h1(doc, '5 Conclusion')
p(doc, 'The Brain Cancer Detection and Classification System provides an automated, accurate, and interpretable approach for preliminary brain tumor detection. By combining YOLO localization with EfficientNet classification and Grad-CAM visualization, the system aims to assist medical professionals in faster and more reliable decision-making.')

h1(doc, 'References')
for ref in ['Redmon, J. et al., "You Only Look Once: Unified, Real-Time Object Detection", CVPR, 2016.', 'Tan, M. and Le, Q., "EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks", ICML, 2019.', 'Selvaraju, R.R. et al., "Grad-CAM: Visual Explanations from Deep Networks via Gradient-based Localization", ICCV, 2017.', 'Flask Documentation - https://flask.palletsprojects.com/', 'Ultralytics YOLO Documentation - https://docs.ultralytics.com/']:
    par = doc.add_paragraph(style='List Bullet')
    r = par.add_run(ref); sf(r)

doc.save('Brain_Cancer_Detection_and_Classification_SRS_Proposal.docx')
print('srs_done')

# SDD
doc = Document()
for _ in range(10): doc.add_paragraph()
p(doc, 'The Islamia University of Bahawalpur', align=WD_ALIGN_PARAGRAPH.CENTER)
for pr in doc.paragraphs[-1].runs: pr.bold=True; sf(pr, size=16)
p(doc, 'Department of Artificial Intelligence ', align=WD_ALIGN_PARAGRAPH.CENTER)
for pr in doc.paragraphs[-1].runs: pr.bold=True; sf(pr, size=14)
for _ in range(6): doc.add_paragraph()
p(doc, 'SOFTWARE DESIGN DESCRIPTION', align=WD_ALIGN_PARAGRAPH.CENTER)
for pr in doc.paragraphs[-1].runs: pr.bold=True; sf(pr, size=16)
p(doc, '(SDD DOCUMENT)', align=WD_ALIGN_PARAGRAPH.CENTER)
for pr in doc.paragraphs[-1].runs: pr.bold=True; sf(pr, size=14)
p(doc, 'for', align=WD_ALIGN_PARAGRAPH.CENTER)
doc.add_paragraph()
p(doc, 'Brain Cancer Detection and Classification System', align=WD_ALIGN_PARAGRAPH.CENTER)
for pr in doc.paragraphs[-1].runs: pr.bold=True; sf(pr, size=16)
doc.add_paragraph()
p(doc, 'By', align=WD_ALIGN_PARAGRAPH.CENTER)
p(doc, 'Student Name(s)', align=WD_ALIGN_PARAGRAPH.CENTER)
p(doc, 'Roll No(s)', align=WD_ALIGN_PARAGRAPH.CENTER)
p(doc, 'Session Spring/Fall 20xx - 20xx', align=WD_ALIGN_PARAGRAPH.CENTER)
doc.add_paragraph()
p(doc, 'Supervisor', align=WD_ALIGN_PARAGRAPH.CENTER)
for pr in doc.paragraphs[-1].runs: pr.bold=True; sf(pr)
p(doc, 'Supervisor Name', align=WD_ALIGN_PARAGRAPH.CENTER)
p(doc, 'Supervisor Designation ', align=WD_ALIGN_PARAGRAPH.CENTER)
doc.add_paragraph()
p(doc, 'Bachelor of Science in Artificial Intelligence ', align=WD_ALIGN_PARAGRAPH.CENTER)
for pr in doc.paragraphs[-1].runs: pr.bold=True; sf(pr, size=14)
for _ in range(4): doc.add_paragraph()

h1(doc, 'Revision History')
t = doc.add_table(rows=1, cols=4)
h = t.rows[0].cells
for i,x in enumerate(['Version','Date','Author','Description']):
    h[i].text = x
    for pr in h[i].paragraphs:
        for rr in pr.runs: sf(rr); rr.bold=True
for _ in range(3):
    row = t.add_row().cells
    for c in row:
        for pr in c.paragraphs:
            for rr in pr.runs: sf(rr)

doc.add_page_break()
h1(doc, 'Table of Contents')
p(doc, '[TABLE OF CONTENTS]')
p(doc, '(To be auto-generated in MS Word: References > Table of Contents)')
doc.add_page_break()

h1(doc, '1 Introduction')
p(doc, 'This Software Design Description (SDD) document describes the design and architecture of the Brain Cancer Detection and Classification System. It details the system modules, data flow, design methodology, and implementation details.')

h1(doc, '2 Design methodology and software process model')
p(doc, 'The system is designed using an Object-Oriented Design (OOP) approach. The development follows an iterative software process model, allowing continuous refinement of the deep learning pipeline, model integration, and user interface.')

h1(doc, '3 System overview')
p(doc, 'The Brain Cancer Detection and Classification System provides automated detection and classification of brain tumors from MRI images using a two-stage deep learning approach. It combines YOLO for localization with EfficientNetB0 for classification and provides Grad-CAM visual explanations for interpretability.')

h2(doc, '3.1 Architectural design')
p(doc, 'The system follows a modular architecture with the following components: User Interface (HTML/CSS/JavaScript), Web Server (Flask), Image Preprocessing (OpenCV), Tumor Detection Module (YOLO - best.pt), Classification Module (EfficientNetB0 - best_model.keras), Explainability Module (Grad-CAM), and Result Visualization.')
p(doc, '[Architectural Design: Client Browser <-> Flask Application <-> Deep Learning Models]')

h2(doc, '3.2 Data flow')
for i,f in enumerate(['User uploads MRI image via web interface.', 'Image is received and preprocessed by the Flask backend.', 'YOLO model detects and localizes tumor regions.', 'EfficientNetB0 classifier analyzes the image to predict tumor type.', 'Grad-CAM generates heatmap for visual explanation.', 'Results with images, predictions, and explanations are displayed to the user.']):
    par = doc.add_paragraph(style='List Number')
    r = par.add_run(f); sf(r)

doc.add_page_break()
h1(doc, '4 Detailed design')
h2(doc, '4.1 Module design')
for m in ['app.py: Main Flask application handling routes (/) and prediction endpoint (/predict).', 'process_image(): Orchestrates the two-stage detection and classification pipeline.', 'generate_gradcam(): Computes Gradient-weighted Class Activation Mapping for explainability.', 'draw_box(): Renders bounding boxes and labels on detection results.', 'templates/index.html: Frontend interface for upload and result visualization.']:
    par = doc.add_paragraph(style='List Bullet')
    r = par.add_run(m); sf(r)

h2(doc, '4.2 Class details')
p(doc, 'The classifier recognizes four classes: glioma, meningioma, no_tumor, and pituitary. Each class is associated with metadata including type, risk level, color coding, and description for display purposes.')

h2(doc, '4.3 Model integration')
p(doc, 'Both models are loaded at application startup: YOLO model from best.pt for object detection, and Keras model from best_model.keras for classification. TensorFlow preprocessing functions are used for model input normalization.')

doc.add_page_break()
h1(doc, '5 User interface design')
p(doc, 'The web interface consists of an upload panel for MRI images, a loading indicator during processing, and a results section displaying original and detected images, diagnosis cards with confidence scores and probabilities, and visual analysis panels showing cropped regions, Grad-CAM heatmaps, and overlay visualizations.')

h1(doc, '6 Implementation details')
for i in ['Backend: Python with Flask framework', 'Deep Learning: TensorFlow/Keras and Ultralytics YOLO', 'Computer Vision: OpenCV for image processing', 'Frontend: HTML5, CSS3, JavaScript', 'Data Handling: NumPy for array operations']:
    par = doc.add_paragraph(style='List Bullet')
    r = par.add_run(i); sf(r)

h1(doc, '7 Testing strategy')
for t in ['Unit Testing: Test individual functions like preprocessing and Grad-CAM generation.', 'Integration Testing: Test end-to-end pipeline from upload to prediction.', 'Model Testing: Validate model loading and inference.', 'UI Testing: Test file upload, display, and error handling.']:
    par = doc.add_paragraph(style='List Bullet')
    r = par.add_run(t); sf(r)

h1(doc, '8 Conclusion')
p(doc, 'The design of the Brain Cancer Detection and Classification System ensures modularity, scalability, and explainability. The two-stage architecture with Grad-CAM provides accurate preliminary diagnosis support while maintaining transparency in model decisions.')

h1(doc, 'References')
for ref in ['Ultralytics YOLO Documentation - https://docs.ultralytics.com/', 'TensorFlow Documentation - https://www.tensorflow.org/', 'Flask Documentation - https://flask.palletsprojects.com/', 'Selvaraju, R.R. et al., "Grad-CAM: Visual Explanations from Deep Networks via Gradient-based Localization", ICCV, 2017.']:
    par = doc.add_paragraph(style='List Bullet')
    r = par.add_run(ref); sf(r)

doc.save('Brain_Cancer_Detection_and_Classification_SDD.docx')
print('sdd_done')
