cd nfsServerPvPvc

helm uninstall nfs-server ./nfsServerChart
helm uninstall pv-chart ./pvChart

# kubectl edit pvc concrete-images-pvc-nfs
# kubectl get pvc concrete-images-pvc-nfs -o json | jq '.metadata.finalizers'

cd ../imageUpload
helm uninstall image-upload ./imageUploadChart

cd ../crackDetection
helm uninstall crack-detection ./crackDetectionChart

cd ../concreteImageGallery
helm uninstall concrete-image-gallery ./concreteImageGalleryChart