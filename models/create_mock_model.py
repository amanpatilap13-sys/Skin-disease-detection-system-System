from tensorflow import keras
from tensorflow.keras.models import load_model
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D

import os

def create_and_save_mock_model():
    # Load MobileNetV2 without the top layer
    base_model = MobileNetV2(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
    
    # Add custom layers for our 5 classes
    x = base_model.output
    x = GlobalAveragePooling2D()(x)
    x = Dense(1024, activation='relu')(x)
    predictions = Dense(5, activation='softmax')(x)
    
    model = Model(inputs=base_model.input, outputs=predictions)
    
    # Save the model
    model_path = os.path.join('models', 'skin_model.h5')
    model.save(model_path)
    print(f"Mock model saved to {model_path}")

if __name__ == '__main__':
    if not os.path.exists(os.path.join('models', 'skin_model.h5')):
        create_and_save_mock_model()
