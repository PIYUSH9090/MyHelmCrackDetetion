(1) Creating Cluster in terraform


```
cd terraform
terraform apply -auto-approve
```

(2) Building docker images

```
cd ../buildConcreteDetection

# Build all apps
cd imageUpload
sh buildImageUploadImage.sh

cd ../crackDetection
sh buildCrackDetectionImage.sh

cd ../concreteImageGallery

echo "Push the concreteGallery docker image"
sh buildConcreteGalleryImage.sh
```

(2) Creating NFS-server

-> Go to `/nfsServerChart` directory,

```
helm install nfs-server ./nfsServerChart
```

-> Now run python file to update `nfs-server CIP` in the pv-pvc helm chart's values.yaml file,

```
python3 populateCIP.py
```

(3) Creating masterChart

-> Installing 4 child chart inside this masterChart 
   
   1) pv-chart
   2) image-upload
   3) crack-detection
   4) concrete-image-gallery

```
helm upgrade --install master-chart ./masterChart
```


kubectl get service/image-upload-svc-lb --watch

kubectl get service/crack-detection-svc-lb --watch

kubectl get service/concrete-image-gallery-svc-lb --watch