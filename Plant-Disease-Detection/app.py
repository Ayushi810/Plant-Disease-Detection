import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image
import json

st.set_page_config(
    page_title="Plant Disease Detection",
    page_icon="🌿"
)

@st.cache_resource
def load_model():
    return tf.keras.models.load_model(
        "plant_disease_model.keras"
    )

model = load_model()

class_names = [
    "Apple___Apple_scab",
    "Apple___Black_rot",
    "Apple___Cedar_apple_rust",
    "Apple___healthy",
    "Blueberry___healthy",
    "Cherry___Powdery_mildew",
    "Cherry___healthy",
    "Corn___Cercospora_leaf_spot",
    "Corn___Common_rust",
    "Corn___Northern_Leaf_Blight",
    "Corn___healthy",
    "Grape___Black_rot",
    "Grape___Esca",
    "Grape___Leaf_blight",
    "Grape___healthy",
    "Orange___Haunglongbing",
    "Peach___Bacterial_spot",
    "Peach___healthy",
    "Pepper,_bell___Bacterial_spot",
    "Pepper,_bell___healthy",
    "Potato___Early_blight",
    "Potato___Late_blight",
    "Potato___healthy",
    "Raspberry___healthy",
    "Soybean___healthy",
    "Squash___Powdery_mildew",
    "Strawberry___Leaf_scorch",
    "Strawberry___healthy",
    "Tomato___Bacterial_spot",
    "Tomato___Early_blight",
    "Tomato___Late_blight",
    "Tomato___Leaf_Mold",
    "Tomato___Septoria_leaf_spot",
    "Tomato___Spider_mites",
    "Tomato___Target_Spot",
    "Tomato___Yellow_Leaf_Curl_Virus",
    "Tomato___Mosaic_virus",
    "Tomato___healthy"
]

st.title("🌿 Plant Disease Detection")
st.write("Upload a plant leaf image to get a model prediction.")

uploaded_file = st.file_uploader(
    "Choose a leaf image",
    type=["jpg", "jpeg", "png"]
)


if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded Leaf", width=300)

    if st.button("Detect Disease"):
        image = image.resize((160, 160))

        img_array = np.array(image, dtype=np.float32)
        img_array = np.expand_dims(img_array, axis=0)
        img_array = img_array / 127.5 - 1.0

        # First calculate predictions
        predictions = model.predict(img_array, verbose=0)

        
        confidence = float(predictions[0][predicted_index]) * 100

        
        st.write("Predicted index:", predicted_index)

        st.subheader("Top 5 Predictions")
        top_indices = np.argsort(predictions[0])[::-1][:5]

        for i in top_indices:
            st.write(
                f"{class_names[i]}: {predictions[0][i] * 100:.2f}%"
            )

        if predicted_index < len(class_names):
            label = class_names[predicted_index]

            st.subheader("Prediction Result")
            st.write(
                "Class:",
                label.replace("___", " - ").replace("_", " ")
            )
            st.write(f"Model confidence: {confidence:.2f}%")

            st.caption(
                "This is an educational model prediction, "
                "not a confirmed plant disease diagnosis."
            )


if st.button("Detect Disease"):

    image = image.resize((160, 160))

    img_array = np.array(image, dtype=np.float32)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = img_array / 127.5 - 1.0

    predictions = model.predict(img_array, verbose=0)

    predicted_index = int(np.argmax(predictions[0]))
    confidence = float(predictions[0][predicted_index]) * 100

    st.write("Number of classes:", len(class_names))
    st.write("Predicted index:", predicted_index)

    st.subheader("Top 5 Predictions")

    top_indices = np.argsort(predictions[0])[::-1][:5]

    for i in top_indices:
        st.write(
            f"{class_names[i]}: {predictions[0][i] * 100:.2f}%"
        )

    label = class_names[predicted_index]

    st.subheader("Prediction Result")
    st.write("Class:", label.replace("___", " - ").replace("_", " "))
    st.write(f"Model confidence: {confidence:.2f}%")



if predicted_index < len(class_names):
    label = class_names[predicted_index]

    st.subheader("Prediction Result")
    st.write("Class:", label.replace("___", " - ").replace("_", " "))
    st.write(f"Model confidence: {confidence:.2f}%")

    st.caption(
        "This is an educational model prediction, "
        "not a confirmed plant disease diagnosis."
    )
