cd buildConcreteDetection

# Build all apps
cd imageUpload
sh buildImageUploadImage.sh

cd ../crackDetection
sh buildCrackDetectionImage.sh

cd ../concreteImageGallery
sh buildConcreteGalleryImage.sh

# set -ex

# echo "Go to /Charts folder to install any charts"
# cd Charts

# echo "First go to inside nfs-server folder"
# cd nfsServerPvPvc

# echo "Create nfs-server helm chart"
# helm install nfs-server ./nfsServerChart

# sleep 5
# echo "Run python file to populate Cluster-IP"
# python populateCIP.py

# echo "Create PV and PVC"
# helm install pv-chart ./pvChart

# cd ../imageUpload/app

# echo "Push the imageUpload docker image"
# sh buildImageUploadImage.sh

# cd ../

# echo "Install image-upload helm chart "
# helm install image-upload ./imageUploadChart

# echo "Go to crack-detection folder"
# cd ../crackDetection/app/

# echo "Push the crackDetection docker image"
# sh buildCrackDetectionImage.sh

# echo "Install crack-detection helm chart"
# cd ../
# helm install crack-detection ./crackDetectionChart

# sleep 5
# echo "Go to concrete-image-gallery folder"
# cd ../concreteImageGallery/app

# echo "Push the concreteGallery docker image"
# sh buildConcreteGalleryImage.sh

# echo "Install concrete-image-gallery helm chart"
# cd ../
# helm install concrete-image-gallery ./concreteImageGalleryChart
