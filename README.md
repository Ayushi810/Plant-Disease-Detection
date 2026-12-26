# 🌿 Plant Disease Detection Using Deep Learning

## 📌 Project Overview
Plant Disease Detection is a deep learning-based application that identifies plant diseases from leaf images using a Convolutional Neural Network (CNN).

The application allows users to upload a plant leaf image and predicts the possible disease along with the model's confidence score.

## 🎯 Features
- Upload plant leaf images (JPG, JPEG, PNG).
- Predict plant diseases using a trained CNN model.
- Display prediction confidence.
- Show the Top 5 predictions.
- Interactive web interface using Streamlit.

## 🛠️ Technologies Used
- Python
- TensorFlow & Keras
- Deep Learning (CNN)
- NumPy
- Pillow (PIL)
- Streamlit
- PlantVillage Dataset

## 📂 Project Structure

```text
Plant-Disease-Detection/
│
├── app.py
├── class_names.json
├── plant_disease_model.keras
├── requirements.txt
└── README.md
```

## 📊 Dataset
This project uses the PlantVillage dataset for plant disease classification.

The dataset contains 38 classes covering different plant species, healthy leaves, and diseased leaves.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Plant-Disease-Detection.git
```

### 2. Navigate to the project folder

```bash
cd Plant-Disease-Detection
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

## 🔍 How It Works
1. Upload a plant leaf image.
2. The image is resized and preprocessed.
3. The trained CNN model analyzes the image.
4. The application displays the predicted disease and confidence score.
5. The Top 5 predictions are also displayed.

## 🚀 Future Improvements
- Improve model accuracy and generalization.
- Support more plant species and diseases.
- Deploy the application online.
- Add treatment and prevention recommendations.

## 👩‍💻 Author
**Ayushi Kumari**

## ⚠️ Disclaimer
This is an educational model prediction and should not be considered a confirmed plant disease diagnosis.
