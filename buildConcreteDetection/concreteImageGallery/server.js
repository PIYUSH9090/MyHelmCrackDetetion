const fs = require('fs');
const express = require('express');
const https = require('https');  // Import the 'https' module for SSL certificate
const path = require('path');

const app = express();

app.set('view engine', 'pug');
app.use('/static', express.static(path.join(__dirname, '/uploads/images/completed')));

app.get('/', (req, res) => {
    let images = getImagesFromDir(path.join(__dirname, '/uploads/images/completed'));
    res.render('index', { title: 'Concrete and Detected Cracks', images: images })
});

// dirPath: target image directory
function getImagesFromDir(dirPath) {
    // ... (your existing code for getting images)
    // All iamges holder, defalut value is empty
    let allImages = [];

    // Iterator over the directory
    let files = fs.readdirSync(dirPath);

    // Iterator over the files and push jpg and png images to allImages array.
    for (file of files) {
        let fileLocation = path.join(dirPath, file);
        var stat = fs.statSync(fileLocation);
        if (stat && stat.isDirectory()) {
            getImagesFromDir(fileLocation); // process sub directories
        } else if (stat && stat.isFile() && ['.jpg', '.png','.jpeg'].indexOf(path.extname(fileLocation)) != -1) {
            allImages.push('static/'+file); // push all .jpf and .png files to all images 
        }
    }

    // return all images in array formate
    return allImages;
}

// Specify the SSL certificate and private key files
const options = {
    key: fs.readFileSync('key.pem'),
    cert: fs.readFileSync('cert.pem')
};

// Create an HTTPS server
const httpsServer = https.createServer(options, app);

// Listen on the desired HTTPS port (e.g., 5051)
httpsServer.listen(5051, function () {
    console.log('Application is running at : https://localhost:5051');
});







// const fs = require('fs');
// const express = require('express');
// const app = express();
// const path = require('path');

// app.set('view engine', 'pug');
// app.use('/static', express.static(path.join(__dirname, '/uploads/images/completed')));
// app.get('/', (req, res) => {
//     let images = getImagesFromDir(path.join(__dirname, '/uploads/images/completed'));
//      res.render('index', { title: 'Concrete and Detected Cracks', images: images })
// });

// // dirPath: target image directory
// function getImagesFromDir(dirPath) {

//     // All iamges holder, defalut value is empty
//     let allImages = [];

//     // Iterator over the directory
//     let files = fs.readdirSync(dirPath);

//     // Iterator over the files and push jpg and png images to allImages array.
//     for (file of files) {
//         let fileLocation = path.join(dirPath, file);
//         var stat = fs.statSync(fileLocation);
//         if (stat && stat.isDirectory()) {
//             getImagesFromDir(fileLocation); // process sub directories
//         } else if (stat && stat.isFile() && ['.jpg', '.png','.jpeg'].indexOf(path.extname(fileLocation)) != -1) {
//             allImages.push('static/'+file); // push all .jpf and .png files to all images 
//         }
//     }

//     // return all images in array formate
//     return allImages;
// }

// app.listen(5051, function () {
//     console.log(`Application is running at : localhost:5051`);
// });
