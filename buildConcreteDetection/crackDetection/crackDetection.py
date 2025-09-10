import numpy as np
import cv2
import os, shutil, logging, time

# Configure logging
logging.basicConfig(filename="error.log", level=logging.INFO)

# Ensure CUDA is available
if not cv2.cuda.getCudaEnabledDeviceCount():
    raise RuntimeError("No CUDA-enabled GPU detected")

def identifyCrack_cuda(inputFolder, outputFolder, imageName):
    img_path = f"{inputFolder}/{imageName}"
    img_cpu = cv2.imread(img_path)
    if img_cpu is None:
        logging.error(f"Cannot read: {img_path}")
        return None

    # Upload to GPU
    gpu_img = cv2.cuda_GpuMat()
    gpu_img.upload(img_cpu)

    # Grayscale
    gpu_gray = cv2.cuda.cvtColor(gpu_img, cv2.COLOR_BGR2GRAY)

    # Blur
    gpu_blur = cv2.cuda.blur(gpu_gray, (3,3))

    # Log transform (on CPU due to lack of CUDA log)
    blur_cpu = gpu_blur.download()
    img_log = (np.log(blur_cpu + 1) / np.log(1 + np.max(blur_cpu))) * 255
    gpu_log = cv2.cuda_GpuMat()
    gpu_log.upload(img_log.astype(np.uint8))

    # Bilateral filter
    gpu_bilat = cv2.cuda.bilateralFilter(gpu_log, 5, 75, 75)

    # Canny
    gpu_edges = cv2.cuda.createCannyEdgeDetector(100,200).detect(gpu_bilat)

    # Morphology
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5,5))
    gpu_closing = cv2.cuda.createMorphologyFilter(
        cv2.MORPH_CLOSE, cv2.CV_8UC1, kernel
    ).apply(gpu_edges)

    # Download for ORB
    closing = gpu_closing.download()

    # ORB on CPU
    orb = cv2.ORB_create(nfeatures=1500)
    kps, desc = orb.detectAndCompute(closing, None)
    featured = cv2.drawKeypoints(closing, kps, None)

    # Save and move
    out_name = imageName.replace(".", "-processed.")
    cv2.imwrite(f"{outputFolder}/{out_name}", featured)
    shutil.move(img_path, f"{outputFolder}/{imageName}")

    return out_name

def main():
    in_dir  = "uploads/images"
    out_dir = "uploads/images/completed"
    os.makedirs(in_dir,  exist_ok=True)
    os.makedirs(out_dir, exist_ok=True)

    logging.info("Starting GPU-accelerated crack detection")
    print("GPU Count:", cv2.cuda.getCudaEnabledDeviceCount())

    while True:
        files = [f for f in os.listdir(in_dir)
                 if os.path.isfile(f"{in_dir}/{f}")]
        if not files:
            time.sleep(10)
            continue

        start = time.time()
        processed = []
        for name in files:
            out = identifyCrack_cuda(in_dir, out_dir, name)
            if out:
                processed.append(out)
        elapsed = time.time() - start

        print(f"Processed {len(processed)} images in {elapsed:.2f}s "
              f"({elapsed/len(processed):.2f}s each)")
        logging.info(f"{processed} in {elapsed:.2f}s")










# import numpy as np
# import cv2
# import glob
# import os, shutil
# import logging, time
# from concurrent.futures import ProcessPoolExecutor
# from multiprocessing import cpu_count

# # Configure logging
# logging.basicConfig(filename="error.log", level=logging.INFO)

# def identifyCrack_single(inputFolder, outputFolder, inputImage):
#     """
#     Single image processing (your original optimized function)
#     """
#     try:
#         # Read the cracked sample image
#         img_path = os.path.join(inputFolder, inputImage)
#         img = cv2.imread(img_path)
        
#         if img is None:
#             logging.error(f"Could not read image: {img_path}")
#             return None
            
#         logging.info(f"Processing image: {inputImage}")
        
#         # Convert into gray scale
#         gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

#         # Image processing (smoothing)
#         blur = cv2.blur(gray, (3, 3))

#         # Apply logarithmic transform
#         img_log = (np.log(blur + 1) / (np.log(1 + np.max(blur)))) * 255
#         img_log = np.array(img_log, dtype=np.uint8)

#         # Image smoothing: bilateral filter
#         bilateral = cv2.bilateralFilter(img_log, 5, 75, 75)

#         # Canny Edge Detection
#         edges = cv2.Canny(bilateral, 100, 200)

#         # Morphological Closing Operator
#         kernel = np.ones((5, 5), np.uint8)
#         closing = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel)

#         # Create feature detecting method
#         orb = cv2.ORB_create(nfeatures=1500)

#         # Make featured Image
#         keypoints, descriptors = orb.detectAndCompute(closing, None)
#         featuredImg = cv2.drawKeypoints(closing, keypoints, None)

#         # Create an output image
#         f = inputImage.replace(".", "-processed.")
#         output_path = os.path.join(outputFolder, f)
#         cv2.imwrite(output_path, featuredImg)
        
#         # Move original image
#         shutil.move(img_path, os.path.join(outputFolder, inputImage))

#         return f
#     except Exception as e:
#         logging.error(f"Error processing {inputImage}: {str(e)}")
#         return None

# def identifyCrack_multi(args):
#     """
#     Multiprocessing wrapper
#     """
#     inputFolder, outputFolder, inputImage = args
#     result = identifyCrack_single(inputFolder, outputFolder, inputImage)
#     return result, inputImage

# def process_images_smart(inputFolder, outputFolder, files):
#     """
#     Smart processing: Use multiprocessing only when beneficial
#     """
#     # Threshold for using multiprocessing (tune based on your needs)
#     MIN_IMAGES_FOR_MULTIPROCESSING = 4
    
#     if len(files) < MIN_IMAGES_FOR_MULTIPROCESSING:
#         # Use sequential processing for small batches
#         print(f"Processing {len(files)} images sequentially...")
#         processed = []
        
#         for imageName in files:
#             print(f"Processing: {imageName}")
#             result = identifyCrack_single(inputFolder, outputFolder, imageName)
            
#             if result:
#                 processed.append(result)
#                 print(f"✓ Processed: {imageName} -> {result}")
#             else:
#                 print(f"✗ Failed: {imageName}")
        
#         return processed
    
#     else:
#         # Use multiprocessing for larger batches
#         print(f"Processing {len(files)} images with multiprocessing...")
#         max_workers = min(cpu_count(), len(files), 4)  # Limit max workers
        
#         args_list = [(inputFolder, outputFolder, img) for img in files]
#         processed = []
        
#         with ProcessPoolExecutor(max_workers=max_workers) as executor:
#             results = executor.map(identifyCrack_multi, args_list)
            
#             for result, original_name in results:
#                 if result:
#                     processed.append(result)
#                     print(f"✓ Processed: {original_name} -> {result}")
#                 else:
#                     print(f"✗ Failed: {original_name}")
        
#         return processed

# def main():
#     inputFolder = 'uploads/images'
#     outputFolder = 'uploads/images/completed'
    
#     # Create directories
#     os.makedirs(inputFolder, exist_ok=True)
#     os.makedirs(outputFolder, exist_ok=True)
    
#     # Enable OpenCV optimizations
#     cv2.setUseOptimized(True)
    
#     logging.info("Starting crack detection service...")
#     print("Crack detection service started. Monitoring for images...")
    
#     while True:
#         try:
#             # Get image files (same as your original)
#             files = [f for f in os.listdir(inputFolder) 
#                     if os.path.isfile(os.path.join(inputFolder, f)) 
#                     and f.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.tiff'))]
            
#             if not files:
#                 print("No images found. Waiting...")
#                 time.sleep(60)  # Keep original 60s wait
#             else:
#                 print(f"Found {len(files)} images to process")
#                 start_time = time.time()
                
#                 # Smart processing decision
#                 processed_images = process_images_smart(inputFolder, outputFolder, files)
                
#                 end_time = time.time()
#                 processing_time = end_time - start_time
                
#                 if processed_images:
#                     print(f"✓ Completed {len(processed_images)} images in {processing_time:.2f} seconds")
#                     print(f"✓ Average: {processing_time/len(processed_images):.2f} seconds per image")
#                     logging.info(f"Processed {len(processed_images)} images in {processing_time:.2f}s")
                
#         except Exception as e:
#             logging.error(f"Error in main loop: {str(e)}")
#             print(f"Error in main loop: {str(e)}")
#             time.sleep(30)

# if __name__ == "__main__":
#     main()
















# import numpy as np
# import cv2
# import glob
# import os, shutil
# import logging, time

# # Configure logging
# logging.basicConfig(filename="error.log", level=logging.INFO)

# def identifyCrack(inputFolder, outputFolder, inputImage):
#     try:
#         # Read the cracked sample image
#         img_path = os.path.join(inputFolder, inputImage)
#         img = cv2.imread(img_path)
        
#         if img is None:
#             logging.error(f"Could not read image: {img_path}")
#             return None
            
#         logging.info(f"Processing image: {inputImage}")
        
#         # Convert into gray scale
#         gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

#         # Image processing (smoothing)
#         # Averaging
#         blur = cv2.blur(gray, (3, 3))

#         # Apply logarithmic transform
#         img_log = (np.log(blur + 1) / (np.log(1 + np.max(blur)))) * 255

#         # Specify the data type
#         img_log = np.array(img_log, dtype=np.uint8)

#         # Image smoothing: bilateral filter
#         bilateral = cv2.bilateralFilter(img_log, 5, 75, 75)

#         # Canny Edge Detection
#         edges = cv2.Canny(bilateral, 100, 200)

#         # Morphological Closing Operator
#         kernel = np.ones((5, 5), np.uint8)
#         closing = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel)

#         # Create feature detecting method
#         orb = cv2.ORB_create(nfeatures=1500)

#         # Make featured Image
#         keypoints, descriptors = orb.detectAndCompute(closing, None)
#         featuredImg = cv2.drawKeypoints(closing, keypoints, None)

#         # Create an output image
#         f = inputImage.replace(".", "-processed.")
#         output_path = os.path.join(outputFolder, f)
#         cv2.imwrite(output_path, featuredImg)
        
#         # Move original image to completed folder
#         shutil.move(img_path, os.path.join(outputFolder, inputImage))

#         return f
#     except Exception as e:
#         logging.error(f"Error processing {inputImage}: {str(e)}")
#         return None

# # Main processing loop (similar to your original)
# def main():
#     inputFolder = 'uploads/images'
#     outputFolder = 'uploads/images/completed'
    
#     # Create directories if they don't exist
#     os.makedirs(inputFolder, exist_ok=True)
#     os.makedirs(outputFolder, exist_ok=True)
    
#     logging.info("Starting crack detection service...")
#     print("Crack detection service started. Monitoring for images...")
    
#     while True:
#         try:
#             inputPathsData = []
#             outputPathsData = []
            
#             # Get list of files in input folder
#             files = [f for f in os.listdir(inputFolder) 
#                     if os.path.isfile(os.path.join(inputFolder, f)) 
#                     and f.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.tiff'))]
            
#             if not files:
#                 print("No images found. Waiting...")
#                 time.sleep(60)
#             else:
#                 print(f"Found {len(files)} images to process")
                
#                 for imageName in files:
#                     print(f"Processing: {imageName}")
#                     optImg = identifyCrack(inputFolder, outputFolder, imageName)
                    
#                     if optImg:
#                         inputPathsData.append(os.path.join(outputFolder, imageName))
#                         outputPathsData.append(os.path.join(outputFolder, optImg))
#                         print(f"Successfully processed: {imageName} -> {optImg}")
#                     else:
#                         print(f"Failed to process: {imageName}")
                
#                 if outputPathsData:
#                     print(f"Completed processing {len(outputPathsData)} images:")
#                     for path in outputPathsData:
#                         print(f"  - {path}")
#                     logging.info(f"Processed images: {outputPathsData}")
                
#         except Exception as e:
#             logging.error(f"Error in main loop: {str(e)}")
#             print(f"Error in main loop: {str(e)}")
#             time.sleep(30)  # Wait before retrying

# if __name__ == "__main__":
#     main()
