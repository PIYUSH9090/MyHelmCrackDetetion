const express = require('express');
const multer = require('multer');
const https = require('https');
const fs = require('fs'); // To read SSL certificate and private key files

const app = express();
const PORT = 3000;
const SSL_PORT = 3000; // Port for HTTPS

// Multer is a middleware used for file uploads
var storage = multer.diskStorage({
  destination: function (req, file, cb) {
    cb(null, __dirname + '/uploads/images');
  },
  filename: function (req, file, cb) {
    cb(null, file.originalname);
  }
});

var upload = multer({ storage: storage }).single('photo');

// Serve static files from the 'public' directory
app.use(express.static('public'));

// Handle file upload
app.post("/upload", (req, res) => {
  upload(req, res, (err) => {
    if (err) {
      res.status(400).send("Something went wrong!");
    }
    res.send(req.file);
  });
});

// Specify the SSL certificate and private key files
const sslOptions = {
  key: fs.readFileSync('key.pem'), // Replace with your private key file
  cert: fs.readFileSync('cert.pem'), // Replace with your SSL certificate file
};

// Create an HTTPS server
const httpsServer = https.createServer(sslOptions, app);

// Listen on the specified SSL_PORT
httpsServer.listen(SSL_PORT, () => {
  console.log(`Listening at https://localhost:${SSL_PORT}`);
});







// // we will use here 2 libraries which is express & multer
// const express = require('express');
// const multer = require('multer');

// // Multer is a middlewar, which is primarily used for uploading files
// var storage = multer.diskStorage({
//   destination: function (req, file, cb) {
//     cb(null, __dirname + '/uploads/images')
//   },
//   filename: function (req, file, cb) {
//     cb(null, file.originalname) //Appending .jpg
//   }
// })

// var upload = multer({ storage: storage }).single('photo');
// // const upload = multer({dest: __dirname + '/uploads/images'}).single('photo');

// const app = express();
// const PORT = 3000;
// // It will use the 3000 port to upload images

// app.use(express.static('public'));

// app.post("/upload", (req, res) => {
//    upload(req, res, (err) => {
//     if(err) {
//       res.status(400).send("Something went wrong!");
//     }
//     res.send(req.file);
//   });
// });
// app.listen(PORT, () => {
//     console.log('Listening at ' + PORT );
// });