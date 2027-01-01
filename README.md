PROJECT SUMMARY: Brain Cancer Detection and Classification System (NeuroScan AI)
University: The Islamia University of Bahawalpur (IUB)
Department: Department of Artificial Intelligence
Degree Program: BS Artificial Intelligence
Submitted By:
F23BARIN1M01218 | ALI AFZAL (Team Leader)
F23BARIN1M01077 | ZOHAIR ASKARY
F23BARIN1M01075 | HASSAAN HAIDER
F23BARIN1M01103 | ABDULLAH ASIF
F23BARIN1M01202 | MUHAMMAD DANISH ALI
F23BARIN1M01079 | TALHA  MUMTAZ
F23BARIN1M01093 | MUHAMMAD BIN ANSAR

Supervisor: Mr.Muzammil Ur Rehman
1. Overview
NeuroScan AI is a web-based deep learning system designed for automated brain tumor detection, classification, and visual explanation from Magnetic Resonance Imaging (MRI) scans. It assists radiologists, medical students, and researchers in preliminary screening by combining accurate deep learning predictions with explainable AI visualizations in an easy-to-use web interface. (Note: This system is intended for educational and preliminary screening support only, not as a substitute for professional medical diagnosis.)
2. Problem Statement
Manual analysis of brain MRI scans is time-consuming, subjective, and prone to human error. Early and accurate differentiation between tumor types is critical for treatment planning, yet specialized expertise is not always readily accessible. This project automates tumor localization and classification while providing visual evidence (heatmaps) to make AI decisions transparent and trustworthy.
3. Objectives
- Detect and localize brain tumor regions in MRI images using YOLO object detection.
- Classify MRI scans into four categories: Glioma, Meningioma, Pituitary Tumor, and No Tumor.
- Provide visual explanations of model predictions using Grad-CAM heatmaps.
- Deliver a simple, intuitive web application for uploading scans and viewing diagnostic results.
4. System Architecture & Working Pipeline
The system uses a two-stage deep learning pipeline served through a Flask backend:
- Stage 1 – Tumor Localization (YOLO): A trained Ultralytics YOLO model (best.pt) scans the input MRI image to locate candidate tumor regions and draws bounding boxes (confidence threshold 0.3), achieving a reported mAP50 of 95.5%.
- Stage 2 – Tumor Classification (EfficientNetB0): A fine-tuned EfficientNetB0 convolutional neural network (best_model.keras, built with TensorFlow/Keras) classifies the MRI scan into Glioma, Meningioma, Pituitary, or No Tumor, achieving a reported accuracy of 91%.
- Stage 3 – Explainable AI (Grad-CAM): The system generates Gradient-weighted Class Activation Mapping heatmaps and blended overlays from the top_conv layer to highlight the exact brain regions that influenced the classifier's prediction.
- Visualization & Output: Bounding boxes labeled with the classifier's predicted class and confidence score, original vs. detected images, Grad-CAM heatmaps, and class probabilities are displayed on a responsive dark-themed web interface. If YOLO finds no bounding box, the system still displays the classification result and Grad-CAM analysis.
5. Tumor Classes and Risk Assessment
- Glioma: Malignant (High Risk) — Aggressive tumors arising from glial cells requiring immediate medical attention.
- Meningioma: Benign (Low–Medium Risk) — Typically slow-growing tumors of the brain's protective membranes, often treatable with surgery.
- Pituitary Tumor: Benign (Low Risk) — Tumors of the pituitary gland that can affect hormone levels and are usually manageable.
- No Tumor: Normal tissue with no detected tumor (Risk: None).
6. Technologies Used
- Programming Language: Python 3.11
- Web Framework: Flask (routes / for the web page and /predict REST API for image inference)
- Deep Learning: TensorFlow/Keras (EfficientNetB0) and Ultralytics YOLO
- Image Processing: OpenCV and NumPy
- Frontend: HTML5, CSS3, and JavaScript (Fetch API, drag-and-drop file upload, dynamic result cards)
- Documentation: SRS (Software Requirements Specification) and SDD (Software Design Description) documents generated via a Python python-docx script (make_docs.py)
7. Testing & Sample Result
The pipeline was tested end-to-end on a sample glioma MRI scan (Te-gl_2.jpg). The model correctly predicted Glioma with 94.23% confidence (other probabilities: Meningioma 5.66%, Pituitary 0.09%, No Tumor 0.02%) and YOLO successfully localized the tumor region with 67.03% detection confidence.
8. Key Features
- Drag-and-drop MRI upload (JPG, JPEG, PNG) with live preview.
- Side-by-side comparison of original MRI and YOLO-annotated detection image.
- Color-coded diagnosis cards showing tumor type, malignancy status, risk level, and medical description.
- Sorted class probability bars and Grad-CAM visual explanations.
- Robust error handling for missing or invalid uploads.
9. Limitations & Future Work
Currently, EfficientNetB0 classifies the full MRI image and applies that label to YOLO's bounding boxes. Future improvements include classifying each cropped tumor region individually, supporting raw clinical DICOM formats, validating on larger multi-center datasets, and deploying the application on a production server.
10. References
- Redmon et al., "You Only Look Once: Unified, Real-Time Object Detection," CVPR 2016.
- Tan & Le, "EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks," ICML 2019.
- Selvaraju et al., "Grad-CAM: Visual Explanations from Deep Networks via Gradient-based Localization," ICCV 2017.
