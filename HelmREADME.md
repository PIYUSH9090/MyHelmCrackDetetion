(1) Creating Cluster, (Same as normal README instruction)

(2) Creating NFS-server

-> Go to `/nfsServerPvPvc` directory,

```
helm install nfs-server ./nfsServerChart
```

-> Now run python file to update `nfs-server CIP` in the pv-pvc helm chart's values.yaml file,

```
python populateCIP.py
```

-> Now install helm chart for pv and pvc

```
helm install pv-chart ./pvChart
```

(3) Start imageUpload app

-> Go to this location `/imageUpload/app/` and run the `buildImageUploadImage.sh` file

```
sh buildImageUploadImage.sh
```

-> Now go to `/imageUpload` folder and install helm chart

```
helm install image-upload ./imageUploadChart
```

(4) Now start crackDetection app

-> Go to this location `/crackDetection/app/` and run the `buildCrackDetectionImage.sh` file

```
sh buildCrackDetectionImage.sh
```

-> Now go to `/crackDetection` folder and install helm chart

```
helm install crack-detection ./crackDetectionChart
```

(5) Now start concrete app

-> Go to this location `/concreteImageGallery/app/` and run the `buildConcreteGalleryImage.sh` file

```
sh buildConcreteGalleryImage.sh
```

-> Now go to `/concreteImageGallery` folder and install helm chart

```
helm install concrete-image-gallery ./concreteImageGalleryChart
```