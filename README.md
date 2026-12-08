# 🛡️ Network Anomaly Detection System

## 📌 Project Overview

The Network Anomaly Detection System is a machine learning-based application designed to classify network traffic into two categories: Normal and Anomaly.

This project uses an optimized ExtraTreesClassifier model to identify potentially anomalous network connections based on network traffic characteristics.

An interactive Streamlit application provides a simple interface for users to enter network traffic details and obtain predictions.

## 🎯 Project Objectives

- Identify anomalous network traffic.
- Classify network connections as Normal or Anomaly.
- Apply machine learning techniques to network intrusion detection.
- Optimize model performance using RandomizedSearchCV.
- Develop an interactive web application using Streamlit.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- ExtraTreesClassifier
- Matplotlib
- Seaborn
- Streamlit
- Joblib

## 📚 Dataset Source and Attribution

This project uses the **NSL-KDD Network Intrusion Detection Dataset**, a benchmark dataset for evaluating network intrusion detection systems.

**Dataset source:** Canadian Institute for Cybersecurity, University of New Brunswick.

**Official dataset page:**  
https://www.unb.ca/cic/datasets/nsl.html

**Research paper reference:**

Tavallaee, M., Bagheri, E., Lu, W., & Ghorbani, A. (2009). *A Detailed Analysis of the KDD CUP 99 Data Set.* IEEE Symposium on Computational Intelligence for Security and Defense Applications (CISDA).

The dataset is included with attribution in accordance with the original distributor's stated terms.

## ⚙️ Machine Learning Workflow

1. Data loading and exploration
2. Data preprocessing and cleaning
3. Categorical feature encoding using OneHotEncoder
4. Training and testing data preparation
5. ExtraTreesClassifier model development
6. Hyperparameter tuning using RandomizedSearchCV
7. Model evaluation using classification metrics
8. Model serialization using Joblib
9. Streamlit application development

## 📊 Model Performance

The optimized ExtraTreesClassifier was evaluated on a test dataset containing 5,039 records.

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 99.76% |
| Weighted Precision | 99.76% |
| Weighted Recall | 99.76% |
| Weighted F1 Score | 99.76% |

### Confusion Matrix

| Actual / Predicted | Anomaly | Normal |
|---|---:|---:|
| Anomaly | 2,337 | 12 |
| Normal | 0 | 2,690 |

The model correctly classified 5,027 out of 5,039 test records.

## 🚀 Application Features

- Interactive Streamlit interface
- Simplified prediction form with 10 user inputs
- Automatic population of the remaining 29 model features using training-data defaults
- Normal and anomaly classification
- Prediction probability visualization
- Model information page

## 📁 Project Structure

```text
Network_Anomaly_Detection/
│
├── app.py
├── config.json
├── network_anomaly_detection_model.pkl
├── confusion_matrix.png
├── requirements.txt
├── README.md
└── .gitignore
```

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Praveen3267/network-anomaly-detection-system.git
```

### 2. Navigate to the Project Folder

```bash
cd network-anomaly-detection-system
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
python -m streamlit run app.py
```

The application will open in your web browser.

## ⚠️ Important Model Limitation

The trained ExtraTreesClassifier expects 39 input features. The simplified Streamlit interface collects only 10 features and fills the remaining 29 features using default values derived from the training dataset.

Therefore, predictions from the simplified interface may not accurately represent actual network traffic. The reported test metrics were obtained using the complete 39-feature model input and should not be interpreted as the performance of the simplified 10-input workflow.

A separately trained and evaluated 10-feature model is recommended for reliable simplified predictions.

## 👨‍💻 Author

**Kona Praveen**

B.Tech – Computer Science and Engineering

GitHub: https://github.com/Praveen3267

LinkedIn: https://www.linkedin.com/in/kona-praveen