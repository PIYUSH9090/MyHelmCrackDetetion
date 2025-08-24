import numpy as np
import cv2
import glob
import os, shutil
import logging, time

# Configure logging
logging.basicConfig(filename="error.log", level=logging.INFO)

def identifyCrack(inputFolder, outputFolder, inputImage):
    try:
        # Read the cracked sample image
        img_path = os.path.join(inputFolder, inputImage)
        img = cv2.imread(img_path)
        
        if img is None:
            logging.error(f"Could not read image: {img_path}")
            return None
            
        logging.info(f"Processing image: {inputImage}")
        
        # Convert into gray scale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # Image processing (smoothing)
        # Averaging
        blur = cv2.blur(gray, (3, 3))

        # Apply logarithmic transform
        img_log = (np.log(blur + 1) / (np.log(1 + np.max(blur)))) * 255

        # Specify the data type
        img_log = np.array(img_log, dtype=np.uint8)

        # Image smoothing: bilateral filter
        bilateral = cv2.bilateralFilter(img_log, 5, 75, 75)

        # Canny Edge Detection
        edges = cv2.Canny(bilateral, 100, 200)

        # Morphological Closing Operator
        kernel = np.ones((5, 5), np.uint8)
        closing = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel)

        # Create feature detecting method
        orb = cv2.ORB_create(nfeatures=1500)

        # Make featured Image
        keypoints, descriptors = orb.detectAndCompute(closing, None)
        featuredImg = cv2.drawKeypoints(closing, keypoints, None)

        # Create an output image
        f = inputImage.replace(".", "-processed.")
        output_path = os.path.join(outputFolder, f)
        cv2.imwrite(output_path, featuredImg)
        
        # Move original image to completed folder
        shutil.move(img_path, os.path.join(outputFolder, inputImage))

        return f
    except Exception as e:
        logging.error(f"Error processing {inputImage}: {str(e)}")
        return None

# Main processing loop (similar to your original)
def main():
    inputFolder = 'uploads/images'
    outputFolder = 'uploads/images/completed'
    
    # Create directories if they don't exist
    os.makedirs(inputFolder, exist_ok=True)
    os.makedirs(outputFolder, exist_ok=True)
    
    logging.info("Starting crack detection service...")
    print("Crack detection service started. Monitoring for images...")
    
    while True:
        try:
            inputPathsData = []
            outputPathsData = []
            
            # Get list of files in input folder
            files = [f for f in os.listdir(inputFolder) 
                    if os.path.isfile(os.path.join(inputFolder, f)) 
                    and f.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.tiff'))]
            
            if not files:
                print("No images found. Waiting...")
                time.sleep(60)
            else:
                print(f"Found {len(files)} images to process")
                
                for imageName in files:
                    print(f"Processing: {imageName}")
                    optImg = identifyCrack(inputFolder, outputFolder, imageName)
                    
                    if optImg:
                        inputPathsData.append(os.path.join(outputFolder, imageName))
                        outputPathsData.append(os.path.join(outputFolder, optImg))
                        print(f"Successfully processed: {imageName} -> {optImg}")
                    else:
                        print(f"Failed to process: {imageName}")
                
                if outputPathsData:
                    print(f"Completed processing {len(outputPathsData)} images:")
                    for path in outputPathsData:
                        print(f"  - {path}")
                    logging.info(f"Processed images: {outputPathsData}")
                
        except Exception as e:
            logging.error(f"Error in main loop: {str(e)}")
            print(f"Error in main loop: {str(e)}")
            time.sleep(30)  # Wait before retrying

if __name__ == "__main__":
    main()
