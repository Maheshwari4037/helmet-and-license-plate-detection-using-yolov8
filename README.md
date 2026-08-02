# Helmet and License Plate Detection using YOLOv8

## 📌 Project Overview

This project is a deep learning-based computer vision system that detects safety helmets, riders, non-helmet riders, and license plates from motorcycle images using the YOLOv8 object detection model. The system is designed to improve road safety by identifying helmet violations and assisting in traffic monitoring.

> **Project Type:** Final Year Team Project

---

## 🚀 Features

- Detects riders wearing helmets
- Detects riders without helmets
- Detects license plates
- Fast and accurate object detection using YOLOv8
- Image-based detection
- Displays detected objects with confidence scores and bounding boxes

---

## 🛠️ Technologies Used

- Python
- YOLOv8 (Ultralytics)
- OpenCV
- PyTorch
- NumPy
- Google Colab
- Roboflow Dataset

---

## 📂 Dataset

The model was trained using a helmet and license plate dataset from Roboflow.

**Classes:**
- Helmet
- Non-Helmet
- Rider
- License Plate

---

## 📁 Project Structure

```
Helmet_NumberPlatte_project/
│── dataset/
│── detection/
│── models/
│── results/
│── gui/
│── train.py
│── detect.py
│── requirements.txt
│── README.md
