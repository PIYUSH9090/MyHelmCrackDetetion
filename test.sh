# until (kubectl get svc image-upload-svc-lb -o jsonpath='{.status.loadBalancer.ingress[0].ip}'; do
#   sleep 5
# done

# until (kubectl get svc crack-detection-svc-lb -o jsonpath='{.status.loadBalancer.ingress[0].ip}'; do
#   sleep 3
# done

# until (kubectl get svc concrete-image-gallery-svc-lb -o jsonpath='{.status.loadBalancer.ingress[0].ip}'; do
#   sleep 3
# done

set -e


echo "ImageUpload service."
ImageUploadIp=""
ImageUploadPort=""
while [ -z $ImageUploadIp ]; do
    sleep 5
    ImageUploadIp=`kubectl get service image-upload-svc-lb --output=jsonpath='{.status.loadBalancer.ingress[0].ip}'`
    ImageUploadPort=`kubectl get service image-upload-svc-lb --output=jsonpath='{.spec.ports[0].port}'`
done

# Now we will get our image upload IP & PORT.
echo "launch "$ImageUploadIp":"$ImageUploadPort

echo "*"
echo "*"


echo "crackdetection Service."
crackdetectionIp=""
crackdetectionPort=""
while [ -z $crackdetectionIp ]; do
    sleep 3
    crackdetectionIp=`kubectl get service crack-detection-svc-lb --output=jsonpath='{.status.loadBalancer.ingress[0].ip}'`
    crackdetectionPort=`kubectl get service crack-detection-svc-lb --output=jsonpath='{.spec.ports[0].port}'`
done

echo "launch "$crackdetectionIp":"$crackdetectionPort

echo "*"
echo "*"

echo "concreteImageGallery service."
concreteImageGalleryIp=""
concreteImageGalleryPort=""
while [ -z $concreteImageGalleryIp ]; do
    sleep 3
    concreteImageGalleryIp=`kubectl get service concrete-image-gallery-svc-lb --output=jsonpath='{.status.loadBalancer.ingress[0].ip}'`
    concreteImageGalleryPort=`kubectl get service concrete-image-gallery-svc-lb --output=jsonpath='{.spec.ports[0].port}'`
done

# Now we will get our image upload IP & PORT.
echo "launch "$concreteImageGalleryIp":"$concreteImageGalleryPort