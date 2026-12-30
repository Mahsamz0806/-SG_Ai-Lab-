from pathlib import Path

import streamlit as st
import numpy as np
from PIL import Image, ImageOps

MODEL_PATH = Path(__file__).parent / "model.keras"
CLASS_NAMES = ["T-shirt/top", "Trouser", "Pullover", "Dress", "Coat",
               "Sandal", "Shirt", "Sneaker", "Bag", "Ankle boot"]

@st.cache_resource
def load_model():
    import tensorflow as tf
    return tf.keras.models.load_model(MODEL_PATH)
def prepare(image, invert):
    image = ImageOps.exif_transpose(image).convert("L")
    if invert:
        image = ImageOps.invert(image)
    image = ImageOps.pad(image, (28, 28), color=0)
    return np.array(image, dtype="float32").reshape(1, 28, 28, 1) / 255.0

st.title("Clothing Classifier")
if not MODEL_PATH.exists():
    st.error("Model Keras tidak ada")
    st.stop()

file = st.file_uploader("Upload an image of clothing", type=["jpg", "jpeg", "png"])
invert = st.checkbox("Image has a light background", value=True)

if file :
    image = Image.open(file)
    st.image(image, width=2000)

    probs = load_model().predict(prepare(image, invert), verbose=0)[0]
    best = int(np.argmax(probs))

    st.success(f"{CLASS_NAMES[best]} ({probs[best] * 100:.1f}%)")
    st.bar_chart(dict(zip(CLASS_NAMES, probs.tolist())), horizontal=True)