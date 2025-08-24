import numpy as np
import cv2
import glob
import os
import shutil
import logging
import time
from flask import Flask, request, jsonify

# Flask application setup
app = Flask(__name__)
logging.basicConfig(filename="error.log", level=logging.INFO)

def identifyCrack(inputFolder, outputFolder, inputImage):
    try:
        img_path = os.path.join(inputFolder, inputImage)
        img = cv2.imread(img_path)
        if img is None:
            raise ValueError(f"Unable to read image: {img_path}")
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        blur = cv2.blur(gray, (3, 3))
        img_log = (np.log(blur + 1) / (np.log(1 + np.max(blur)))) * 255
        img_log = np.array(img_log, dtype=np.uint8)
        bilateral = cv2.bilateralFilter(img_log, 5, 75, 75)
        edges = cv2.Canny(bilateral, 100, 200)
        kernel = np.ones((5, 5), np.uint8)
        closing = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel)
        orb = cv2.ORB_create(nfeatures=1500)
        keypoints, descriptors = orb.detectAndCompute(closing, None)
        featuredImg = cv2.drawKeypoints(closing, keypoints, None)
        f = inputImage.replace(".", "-processed.")
        out_path = os.path.join(outputFolder, f)
        cv2.imwrite(out_path, featuredImg)
        shutil.move(img_path, os.path.join(outputFolder, inputImage))
        return f
    except Exception as e:
        logging.error(e)
        return None

@app.route("/process", methods=["POST"])
def process_images():
    inputFolder = 'uploads/images'
    outputFolder = 'uploads/images/completed'
    os.makedirs(outputFolder, exist_ok=True)
    files = [f for f in os.listdir(inputFolder) if os.path.isfile(os.path.join(inputFolder, f))]
    if not files:
        return jsonify({"status": "no files"}), 204

    processed = []
    for imageName in files:
        result = identifyCrack(inputFolder, outputFolder, imageName)
        if result:
            processed.append(result)
    return jsonify({"processed": processed}), 200

if __name__ == "__main__":
    # For local debugging; in container we'll use Gunicorn
    app.run(host="0.0.0.0", port=8081)
