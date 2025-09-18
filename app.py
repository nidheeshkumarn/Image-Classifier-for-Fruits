from flask import Flask, request, render_template
import numpy as np
from tensorflow.keras.preprocessing import image
from tensorflow.keras.models import load_model

app = Flask(__name__)

# Load the pre-trained model
model = load_model('fruit_classification_model.h5')

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        f = request.files['file']
        filename = f.filename
        f.save(filename)

        # Load the image and preprocess it
        img = image.load_img(filename, target_size=(100, 100))  # Ensure this matches your model's input size
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0) / 255.0

        # Make predictions
        predictions = model.predict(img_array)
        predicted_class = np.argmax(predictions[0])

        # Mapping from class indices to fruit names
        class_names = ['Apple', 'Banana', 'Cherry', 'Chickoo', 'Grapes', 'Kiwi', 'Mango', 'Orange', 'Strawberry']
        result = class_names[predicted_class]

        return render_template('result.html', prediction=result)

if __name__ == '__main__':
    app.run(debug=True)
