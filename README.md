# 🚦 UrbanFlow-AI -- AI-Powered Traffic Congestion Prediction & Vehicle Detection

<p align="center">
  <b>Intelligent Traffic Analysis using Machine Learning and Computer Vision</b><br>
  Predict traffic congestion and estimate traffic density with Random Forest & YOLOv8.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/YOLOv8-Ultralytics-green" alt="YOLOv8">
  <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-red?logo=opencv" alt="OpenCV">
  <img src="https://img.shields.io/badge/Scikit--Learn-ML-orange?logo=scikitlearn" alt="Scikit-Learn">
  <img src="https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit" alt="Streamlit">
  <img src="https://img.shields.io/badge/License-MIT-yellow" alt="License">
</p>

------------------------------------------------------------------------

# 📑 Table of Contents

-   📌 Project Overview
-   ⭐ Key Highlights
-   ✨ Features
-   🏗️ System Architecture
-   🧠 AI Models
-   📊 Machine Learning Performance
-   🛠 Technology Stack
-   📂 Project Structure
-   📂 Dataset
-   🚀 Installation
-   ▶️ Run the Application
-   📷 Dashboard Modules
-   📸 Screenshots
-   🎥 Demo
-   🎯 Future Enhancements

------------------------------------------------------------------------

# 📌 Project Overview

UrbanFlow-AI is an AI-powered traffic analysis system that combines
**Machine Learning** and **Computer Vision** to predict traffic
congestion levels and estimate traffic density from images and videos.

## ⭐ Key Highlights

-   🚦 Traffic Congestion Prediction using Random Forest
-   🚗 Vehicle Detection & Counting using YOLOv8
-   📹 Image & Video Processing
-   📊 Traffic Density Estimation
-   🌐 Interactive Streamlit Dashboard
-   🧩 Synthetic Dataset Generation Pipeline
-   📁 Automatic Output Generation

------------------------------------------------------------------------

# ✨ Features

## 📊 Traffic Congestion Prediction

Predict congestion levels using traffic incident attributes.

## 🚗 Vehicle Detection

-   Car
-   Bus
-   Truck
-   Motorcycle
-   Bicycle

Supports image/video upload, annotated output, vehicle counting, and
traffic density estimation.

------------------------------------------------------------------------

# 🏗️ System Architecture

``` text
Traffic Images / Videos
          │
          ▼
     YOLOv8 Detection
          │
          ▼
    Vehicle Counting
          │
          ▼
Traffic Density Estimation
          │
          ▼
   Streamlit Dashboard

Traffic Incident Dataset
          │
          ▼
 Data Preprocessing
          │
          ▼
 Random Forest Model
          │
          ▼
Congestion Prediction
```

------------------------------------------------------------------------

# 🧠 AI Models

-   **YOLOv8** -- Vehicle detection and counting
-   **Random Forest** -- Traffic congestion prediction

------------------------------------------------------------------------

# 📊 Machine Learning Performance

  Metric             Value
  ----------- ------------
  Accuracy      **99.75%**
  Precision     **99.75%**
  Recall        **99.75%**
  F1 Score      **99.75%**

> Model trained on a synthetically generated traffic incidents dataset.

------------------------------------------------------------------------

# 🛠 Technology Stack

-   Python
-   Scikit-learn
-   YOLOv8
-   OpenCV
-   Pandas
-   NumPy
-   Matplotlib
-   Seaborn
-   Streamlit

------------------------------------------------------------------------

# 📂 Project Structure

``` text
UrbanFlow-AI/
├── app.py
├── requirements.txt
├── assets/
│   └── screenshots/
├── data/
│   ├── ai_images/
│   └── raw/
├── models/
├── outputs/
│   ├── detections/
│   ├── figures/
│   └── reports/
├── src/
│   ├── dataset_config.py
│   ├── dataset_generator.py
│   ├── dataset_validator.py
│   ├── eda.py
│   ├── ml_model.py
│   └── vehicle_counter.py
└── README.md
```

------------------------------------------------------------------------

# 📂 Dataset

The repository includes the scripts required to generate the synthetic
dataset instead of the generated CSV.

Generation pipeline:

``` text
src/
├── dataset_config.py
├── dataset_generator.py
└── dataset_validator.py
```

Generated dataset location:

``` text
data/raw/traffic_incidents_dataset.csv
```

Dataset summary:

-   Records: **2,000**
-   Features: **15**
-   Target: **Congestion Level**


Download few images and videos to test YOLOv8 from websites

-   Pexels
-   Pixabay
-   Unsplash
------------------------------------------------------------------------

# 🚀 Installation

``` bash
git clone https://github.com/Lakshyagaarg/UrbanFlowAI--AI-Powered-Traffic-Congestion-Prediction-Vehicle-Detection.git
cd UrbanFlow-AI
python -m venv .venv
```

Windows

``` bash
.venv\Scripts\activate
pip install -r requirements.txt
```

Linux/macOS

``` bash
source .venv/bin/activate
pip install -r requirements.txt
```

------------------------------------------------------------------------

# ▶️ Run

``` bash
streamlit run app.py
```

------------------------------------------------------------------------

# 📷 Dashboard Modules

-   📊 Congestion Prediction
-   🚗 Vehicle Detection (Image)
-   🎥 Vehicle Detection (Video)

------------------------------------------------------------------------

# 📸 Screenshots

## Traffic Congestion Prediction

![Congestion Prediction](assets/screenshots/congestion_prediction.png)

## Vehicle Detection (Image)

![Vehicle Detection
Image](assets/screenshots/vehicle_detection_image.png)

## Vehicle Detection (Video)

![Vehicle Detection
Video](assets/screenshots/vehicle_detection_video.png)

------------------------------------------------------------------------

# 🎥 Demo

Watch the complete project demonstration here:

🔗 **Google Drive:**  

https://drive.google.com/file/d/1tXt00DdiOPm0OFwMWv4SWfnW31uA0PiX/view?usp=sharing


------------------------------------------------------------------------

# 🎯 Future Enhancements

-   Live CCTV Monitoring
-   Traffic Hotspot Prediction
-   Smart Signal Optimization
-   Emergency Vehicle Prioritization
-   Cloud Deployment
-   Multi-Camera Monitoring
