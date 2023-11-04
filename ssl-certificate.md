# Generate a private key (key.pem)
```
openssl genpkey -algorithm RSA -out key.pem
```

# Generate a self-signed certificate (cert.pem) using the private key
```
openssl req -new -key key.pem -x509 -days 365 -out cert.pem
```

Give above 2 command in root location of server.js and we can create key.pem and cert.pem file.

Note : No need to create it, It's just FYI.