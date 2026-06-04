from flask import Flask, render_template, request, send_from_directory
import tensorflow as tf
import numpy as np
from PIL import Image
import os

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "uploads"

model = tf.keras.models.load_model("tiger_model.h5")
IMG_SIZE = 224

os.makedirs("uploads", exist_ok=True)

def predict_image(image_path):
    img = Image.open(image_path).convert("RGB")
    img = img.resize((IMG_SIZE, IMG_SIZE))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)[0][0]
    return prediction

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    confidence = None
    image_url = None

    if request.method == "POST":
        file = request.files["image"]
        if file:
            file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(file_path)

            pred = predict_image(file_path)

            if pred > 0.95:  
                result = "TIGER"
                confidence = pred * 100
            else:
                result = "NOT TIGER"
                confidence = (1 - pred) * 100

            image_url = file.filename

    return render_template(
        "index.html",
        result=result,
        confidence=confidence,
        image_url=image_url
    )


@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(app.config["UPLOAD_FOLDER"], filename)


if __name__ == "__main__":
    app.run(debug=True)
