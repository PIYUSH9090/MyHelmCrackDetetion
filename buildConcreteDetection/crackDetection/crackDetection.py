import cv2
import math
import numpy as np
import scipy.ndimage
import os
import glob
import shutil
import time
import threading
from http.server import HTTPServer, SimpleHTTPRequestHandler


# ---------------- Crack detection functions ----------------
def orientated_non_max_suppression(mag, ang):
    ang_quant = np.round(ang / (np.pi / 4)) % 4
    winE = np.array([[0, 0, 0], [1, 1, 1], [0, 0, 0]])
    winSE = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
    winS = np.array([[0, 1, 0], [0, 1, 0], [0, 1, 0]])
    winSW = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]])

    magE = non_max_suppression(mag, winE)
    magSE = non_max_suppression(mag, winSE)
    magS = non_max_suppression(mag, winS)
    magSW = non_max_suppression(mag, winSW)

    mag[ang_quant == 0] = magE[ang_quant == 0]
    mag[ang_quant == 1] = magSE[ang_quant == 1]
    mag[ang_quant == 2] = magS[ang_quant == 2]
    mag[ang_quant == 3] = magSW[ang_quant == 3]
    return mag


def non_max_suppression(data, win):
    data_max = scipy.ndimage.filters.maximum_filter(data, footprint=win, mode="constant")
    data_max[data != data_max] = 0
    return data_max


def process_image(image_path, with_nmsup=True):
    print(f"Processing {os.path.basename(image_path)}...")
    gray_image = cv2.imread(image_path, 0)
    if gray_image is None:
        print(f"Warning: Could not read {image_path}, skipping.")
        return None

    fudgefactor = 1.3
    sigma = 21
    kernel_size = 2 * math.ceil(2 * sigma) + 1

    gray_image = gray_image / 255.0
    blur = cv2.GaussianBlur(gray_image, (kernel_size, kernel_size), sigma)
    gray_image = cv2.subtract(gray_image, blur)

    sobelx = cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=3)
    sobely = cv2.Sobel(gray_image, cv2.CV_64F, 0, 1, ksize=3)
    mag = np.hypot(sobelx, sobely)
    ang = np.arctan2(sobely, sobelx)

    threshold = 4 * fudgefactor * np.mean(mag)
    mag[mag < threshold] = 0

    if with_nmsup:
        mag = orientated_non_max_suppression(mag, ang)
        mag[mag > 0] = 255
        mag = mag.astype(np.uint8)
    else:
        mag = cv2.normalize(mag, None, 0, 255, cv2.NORM_MINMAX)

    kernel = np.ones((5, 5), np.uint8)
    result = cv2.morphologyEx(mag, cv2.MORPH_CLOSE, kernel)
    return result


# ---------------- Health endpoint ----------------
class HealthHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(b"Crack Detection Service is running.\n")
        else:
            # any other path returns 404
            self.send_response(404)
            self.end_headers()

def start_health_server():
    server = HTTPServer(("", 8081), HealthHandler)
    print("Health check server running on port 8081")
    server.serve_forever()


# ---------------- Main loop ----------------
def main():
    input_folder = "uploads/images/"
    output_folder = os.path.join(input_folder, "completed")
    os.makedirs(input_folder, exist_ok=True)

    while True:
        image_files = glob.glob(os.path.join(input_folder, "*.*"))

        if not image_files:
            time.sleep(5)
            continue

        if not os.path.exists(output_folder):
            print(f"Creating output folder: {output_folder}")
            os.makedirs(output_folder)

        for image_path in image_files:
            try:
                filename = os.path.basename(image_path)
                name, ext = os.path.splitext(filename)
                processed_name = f"{name}-processed{ext}"

                processed = process_image(image_path)
                if processed is not None:
                    temp_path = os.path.join("/tmp", processed_name)
                    cv2.imwrite(temp_path, processed)

                    final_path = os.path.join(output_folder, processed_name)
                    shutil.move(temp_path, final_path)

                    # move original image too
                    shutil.move(image_path, os.path.join(output_folder, filename))

                    print(f"Processed and moved {filename} → {processed_name}")
            except Exception as e:
                print(f"Error processing {image_path}: {e}")

        time.sleep(2)


if __name__ == "__main__":
    # Start health endpoint in background
    threading.Thread(target=start_health_server, daemon=True).start()
    # Start the image-processing watcher
    main()





# import cv2
# import math
# import numpy as np
# import scipy.ndimage
# import os
# import glob
# import shutil
# import time


# def orientated_non_max_suppression(mag, ang):
#     ang_quant = np.round(ang / (np.pi / 4)) % 4
#     winE = np.array([[0, 0, 0], [1, 1, 1], [0, 0, 0]])
#     winSE = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
#     winS = np.array([[0, 1, 0], [0, 1, 0], [0, 1, 0]])
#     winSW = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]])

#     magE = non_max_suppression(mag, winE)
#     magSE = non_max_suppression(mag, winSE)
#     magS = non_max_suppression(mag, winS)
#     magSW = non_max_suppression(mag, winSW)

#     mag[ang_quant == 0] = magE[ang_quant == 0]
#     mag[ang_quant == 1] = magSE[ang_quant == 1]
#     mag[ang_quant == 2] = magS[ang_quant == 2]
#     mag[ang_quant == 3] = magSW[ang_quant == 3]
#     return mag


# def non_max_suppression(data, win):
#     data_max = scipy.ndimage.filters.maximum_filter(data, footprint=win, mode="constant")
#     data_max[data != data_max] = 0
#     return data_max


# def process_image(image_path, with_nmsup=True):
#     print(f"Processing {os.path.basename(image_path)}...")
#     gray_image = cv2.imread(image_path, 0)
#     if gray_image is None:
#         print(f"Warning: Could not read {image_path}, skipping.")
#         return None

#     fudgefactor = 1.3
#     sigma = 21
#     kernel_size = 2 * math.ceil(2 * sigma) + 1

#     gray_image = gray_image / 255.0
#     blur = cv2.GaussianBlur(gray_image, (kernel_size, kernel_size), sigma)
#     gray_image = cv2.subtract(gray_image, blur)

#     sobelx = cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=3)
#     sobely = cv2.Sobel(gray_image, cv2.CV_64F, 0, 1, ksize=3)
#     mag = np.hypot(sobelx, sobely)
#     ang = np.arctan2(sobely, sobelx)

#     threshold = 4 * fudgefactor * np.mean(mag)
#     mag[mag < threshold] = 0

#     if with_nmsup:
#         mag = orientated_non_max_suppression(mag, ang)
#         mag[mag > 0] = 255
#         mag = mag.astype(np.uint8)
#     else:
#         mag = cv2.normalize(mag, None, 0, 255, cv2.NORM_MINMAX)

#     kernel = np.ones((5, 5), np.uint8)
#     result = cv2.morphologyEx(mag, cv2.MORPH_CLOSE, kernel)
#     return result


# def main():
#     input_folder = "uploads/images/"
#     output_folder = os.path.join(input_folder, "completed")

#     os.makedirs(input_folder, exist_ok=True)

#     while True:
#         image_files = glob.glob(os.path.join(input_folder, "*.*"))

#         if not image_files:
#             time.sleep(5)  # wait before checking again
#             continue

#         # Create "completed" folder ONLY when needed
#         if not os.path.exists(output_folder):
#             print(f"Creating output folder: {output_folder}")
#             os.makedirs(output_folder)

#         for image_path in image_files:
#             try:
#                 filename = os.path.basename(image_path)
#                 name, ext = os.path.splitext(filename)
#                 processed_name = f"{name}-processed{ext}"

#                 # process image
#                 processed = process_image(image_path)
#                 if processed is not None:
#                     temp_path = os.path.join("/tmp", processed_name)
#                     cv2.imwrite(temp_path, processed)

#                     final_path = os.path.join(output_folder, processed_name)
#                     shutil.move(temp_path, final_path)

#                     # also move original image into completed folder
#                     shutil.move(image_path, os.path.join(output_folder, filename))

#                     print(f"Processed and moved {filename} → {processed_name}")

#             except Exception as e:
#                 print(f"Error processing {image_path}: {e}")

#         time.sleep(2)  # short pause before next check


# if __name__ == "__main__":
#     main()











# # import os
# # import cv2
# # from flask import Flask, request, render_template, send_from_directory

# # app = Flask(__name__)

# # # Folder structure
# # UPLOAD_FOLDER = "uploads/images"
# # COMPLETED_FOLDER = os.path.join(UPLOAD_FOLDER, "completed")

# # # Ensure directories exist
# # os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# # os.makedirs(COMPLETED_FOLDER, exist_ok=True)


# # def process_image(image_path, filename):
# #     """Apply OpenCV crack detection and save processed image in COMPLETED folder"""
# #     img = cv2.imread(image_path)
# #     gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# #     # Apply Canny edge detection
# #     edges = cv2.Canny(gray, 100, 200)
# #     edges_colored = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

# #     # Overlay cracks on original image
# #     processed = cv2.addWeighted(img, 0.8, edges_colored, 1, 0)

# #     # Rename file -> crack_01.png → crack_01-processed.png
# #     name, ext = os.path.splitext(filename)
# #     new_filename = f"{name}-processed{ext}"
# #     new_path = os.path.join(COMPLETED_FOLDER, new_filename)

# #     cv2.imwrite(new_path, processed)
# #     return new_filename


# # @app.route("/", methods=["GET", "POST"])
# # def upload_file():
# #     if request.method == "POST":
# #         file = request.files["file"]
# #         if file:
# #             filepath = os.path.join(UPLOAD_FOLDER, file.filename)
# #             file.save(filepath)

# #             processed_filename = process_image(filepath, file.filename)

# #             return render_template(
# #                 "index.html",
# #                 filename=file.filename,
# #                 processed_filename=processed_filename,
# #             )
# #     return render_template("index.html")


# # @app.route("/uploads/<filename>")
# # def uploaded_file(filename):
# #     return send_from_directory(COMPLETED_FOLDER, filename)


# # if __name__ == "__main__":
# #     app.run(host="0.0.0.0", port=5051)
