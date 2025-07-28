mkcert concretecrackgallery.in

kubectl create secret tls concrete-gallery-tls \
  --cert=concretecrackgallery.in.pem \
  --key=concretecrackgallery.in-key.pem \
  -n default

Run DOK-deploy pipeline 

mkcert -install
