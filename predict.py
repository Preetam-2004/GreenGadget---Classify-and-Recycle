from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np

# Load the saved model
model = load_model('dam.h5')

# Define class labels (update according to your dataset)
CLASS_LABELS = ['1','2','3','4','5','6']

# Function to predict class of an image
def predict_image(img_path):
    img_width, img_height = 224, 224  # Use same size as training
    img = image.load_img(img_path, target_size=(img_width, img_height))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = img_array / 255.0  # Normalize

    # Predict
    predictions = model.predict(img_array)
    predicted_class_index = np.argmax(predictions[0])
    predicted_label = CLASS_LABELS[predicted_class_index]
    
    print(f"Predicted Class: {predicted_label}")
    return predicted_label

# Example usage
predict_image("normalLaptop.jpg")
