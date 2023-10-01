set -ex

cd buildConcreteDetection

# Build all apps
cd imageUpload
sh buildImageUploadImage.sh

cd ../crackDetection
sh buildCrackDetectionImage.sh

cd ../concreteImageGallery

echo "Push the concreteGallery docker image"
sh buildConcreteGalleryImage.sh

echo "Coming to root dir"
cd ../..
echo "Create nfs-server helm chart"
helm install nfs-server ./nfsServerChart

sleep 5
echo "Run python file to populate Cluster-IP"
python3 populateCIP.py


echo "Running the 4 child charts in master-chart"
helm install master-chart ./masterChart
