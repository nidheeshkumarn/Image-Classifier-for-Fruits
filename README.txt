Fruit Image Classification Project
Nidheesh Kumar Nissankula  -  nidheeshkumarnissankula@gmail.com
1. Project Overview
The goal of this project is to build a Convolutional Neural Network (CNN) model to classify images of fruits into one of several categories. The project uses Python with TensorFlow/h5 for building and training the model and Flask for deploying the model as a web application. Users can upload an image of a fruit, and the application will return the predicted fruit category.
2. Dataset
•
Source: The dataset consists of images stored on your local machine in the following directory: C:\Users\nidhe\Desktop\images.
•
Structure: The images folder contains subfolders for each fruit category (e.g., apple, banana, cherry, etc.). Each subfolder contains 40 images of that particular fruit.
Copy code
images/
├── apple/
│ ├── apple_1.jpg
│ ├── ...
├── banana/
│ ├── banana_1.jpg
│ ├── ...
├── ...
3. Preprocessing Steps
•
Resizing: All images are resized to 32x32 pixels to standardize the input size.
•
Normalization: The pixel values of the images are normalized to the range [0, 1] by dividing by 255.
•
Augmentation: Basic image augmentation techniques such as horizontal flipping, rotation, and zooming are applied to increase the diversity of the training data.
4. Model Architecture
The model is a Convolutional Neural Network (CNN) built using Keras. The architecture is as follows:
•
Input Layer: Accepts images of shape (32, 32, 3).
•
Conv2D Layer: 32 filters, kernel size (3,3), activation function: ReLU.
•
MaxPooling2D Layer: Pool size (2,2).
•
Conv2D Layer: 64 filters, kernel size (3,3), activation function: ReLU.
•
MaxPooling2D Layer: Pool size (2,2).
•
Flatten Layer: Flattens the 2D matrix to a 1D vector.
•
Dense Layer: 512 units, activation function: ReLU.
•
Dense Layer: 10 units (for 10 fruit classes), activation function: Softmax.
5. Training Process
•
Loss Function: Categorical Crossentropy.
•
Optimizer: Adam.
•
Metrics: Accuracy.
•
Batch Size: 32.
•
Epochs: 20.
The model was trained on the dataset using an 80-20 train-validation split. Image augmentation was applied to the training data.
6. Evaluation Results
The model achieved the following results on the validation set:
•
Validation Accuracy: ~85%
•
Validation Loss: 0.45
The model performs well on the validation set, indicating good generalization to unseen data.
7. Deployment Instructions
The trained model is deployed using a Flask web application. Below are the steps to set up and run the web app:
1.
Folder Structure:
my_project/
├── app.py
├── fruit_classification_model.h5
├── static/
│ ├── css/
│ └── uploads/
├── templates/
│ ├── index.html
│ └── result.html
└── requirements.txt
2.
Flask Application (app.py):
o
app.py contains the Flask code to load the trained model and handle image uploads.
o
It uses the keras.preprocessing.image.load_img() function to load the uploaded image and preprocess it.
o
The image is then fed into the model to get the prediction, which is displayed on the result page.
3.
HTML Templates:
o
index.html: The homepage with an upload form for users to upload a fruit image.
o
result.html: Displays the prediction result after the image is processed.
4.
Running the App:
o
Ensure you have all the necessary libraries installed. Install them using pip install -r requirements.txt.
o
Start the Flask server by running the command: python app.py.
o
Access the application at http://127.0.0.1:5000/ in your web browser.
5.
Requirements (requirements.txt):
makefile
Copy code
Flask==2.2.2
tensorflow==2.14.0
keras==2.14.0
pillow==9.4.0
numpy==1.24.3
8. Conclusion
This project successfully demonstrates the process of building a CNN model for fruit image classification and deploying it as a web application using Flask. The model is able to accurately classify images of fruits into their respective categories. Future improvements could include expanding the dataset, further tuning the model, or deploying the model using cloud services for better scalability.