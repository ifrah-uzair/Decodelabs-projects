# 🌸 Iris Classification Project

A machine learning classification project developed using the Iris dataset to classify flower species based on their physical measurements. This project demonstrates the complete machine learning workflow, including data loading, exploratory data analysis (EDA), preprocessing, model training, evaluation, and prediction.

---

## 📌 Project Objective

The objective of this project is to build a basic classification model using the K-Nearest Neighbors (KNN) algorithm. The model predicts the species of an Iris flower using four input features.

---

## 📂 Project Structure

```
Iris-Classification-Project/
│
├── data/
│   └── iris.csv
│
├── models/
│   └── knn_model.pkl
│
├── notebooks/
│
├── outputs/
│   ├── confusion_matrix.png
│   ├── species_distribution.png
│   ├── correlation_heatmap.png
│   ├── pairplot.png
│   └── boxplot.png
│
├── src/
│   ├── data_loader.py
│   ├── preprocess.py
│   ├── train.py
│   ├── evaluate.py
│   ├── predict.py
│   └── eda.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Dataset

- Dataset: Iris Dataset
- Source: Scikit-learn
- Total Samples: 150
- Number of Features: 4
- Number of Classes: 3

Classes:

- Setosa
- Versicolor
- Virginica

---

## ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib

---

## 🚀 Machine Learning Workflow

- Load Dataset
- Perform Exploratory Data Analysis (EDA)
- Data Preprocessing
- Train/Test Split
- Train KNN Model
- Evaluate Model
- Save Trained Model
- Predict New Samples

---

## 📈 Model Evaluation

The model is evaluated using:

- Accuracy Score
- Classification Report
- Confusion Matrix

---

## 📊 Generated Outputs

The project automatically generates:

- Species Distribution Plot
- Correlation Heatmap
- Pair Plot
- Box Plot
- Confusion Matrix
- Trained Model (.pkl)

---

## ▶️ Run the Project

### Train Model

```bash
python -m src.train
```

### Run EDA

```bash
python -m src.eda
```

### Predict Species

```bash
python -m src.predict
```

---

## 👩‍💻 Author

**Ifrah Uzair**

Software Engineering Student