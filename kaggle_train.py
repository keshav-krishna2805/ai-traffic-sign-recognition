import numpy as np
import pandas as pd
import os
from PIL import Image
from sklearn.model_selection import train_test_split
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPool2D, Dense, Flatten, Dropout

# Try to automatically find the correct dataset path in Kaggle
data_dir = None
for root, dirs, files in os.walk('/kaggle/input'):
    if 'Train' in dirs and 'Test' in dirs:
        data_dir = root
        break

if data_dir is None:
    data_dir = '/kaggle/input/gtsrb-german-traffic-sign' # fallback

def load_data(directory):
    data = []
    labels = []
    classes = 43
    
    print("Loading images from Kaggle dataset directory...")
    for i in range(classes):
        path = os.path.join(directory, 'Train', str(i))
        # Add basic check to make sure path works
        if not os.path.exists(path):
            continue
            
        images = os.listdir(path)
        for a in images:
            try:
                img_path = os.path.join(path, a)
                image = Image.open(img_path)
                image = image.resize((30,30))
                image = np.array(image)
                data.append(image)
                labels.append(i)
            except Exception as e:
                # ignore corrupt images
                pass
                
    return np.array(data), np.array(labels)

def build_model(input_shape, num_classes):
    model = Sequential()
    model.add(Conv2D(filters=32, kernel_size=(5,5), activation='relu', input_shape=input_shape))
    model.add(Conv2D(filters=32, kernel_size=(5,5), activation='relu'))
    model.add(MaxPool2D(pool_size=(2, 2)))
    model.add(Dropout(rate=0.25))
    
    model.add(Conv2D(filters=64, kernel_size=(3, 3), activation='relu'))
    model.add(Conv2D(filters=64, kernel_size=(3, 3), activation='relu'))
    model.add(MaxPool2D(pool_size=(2, 2)))
    model.add(Dropout(rate=0.25))
    
    model.add(Flatten())
    model.add(Dense(256, activation='relu'))
    model.add(Dropout(rate=0.5))
    model.add(Dense(num_classes, activation='softmax'))
    
    model.compile(loss='categorical_crossentropy', optimizer='adam', metrics=['accuracy'])
    return model

if __name__ == '__main__':
    if not os.path.exists(data_dir):
         print(f"Error: {data_dir} not found. Did you add the dataset to your Kaggle Notebook?")
    else:
        # Load the data
        data, labels = load_data(data_dir)
        print(f"Successfully loaded {len(data)} images!")
        
        # Split into train and test sets
        X_train, X_test, y_train, y_test = train_test_split(data, labels, test_size=0.2, random_state=42)
        
        # Label encode
        y_train = to_categorical(y_train, 43)
        y_test = to_categorical(y_test, 43)
        
        # Build the model
        model = build_model(X_train.shape[1:], 43)
        
        # Train the model
        print("Starting training process...")
        epochs = 15
        history = model.fit(X_train, y_train, batch_size=32, epochs=epochs, validation_data=(X_test, y_test))
        
        # Save the model
        model.save("/kaggle/working/traffic_classifier.h5")
        print("\nTraining finished! Model saved to /kaggle/working/traffic_classifier.h5")
        
        # Evaluate model on test data
        print("\nEvaluating model on test data...")
        loss, test_accuracy = model.evaluate(X_test, y_test, verbose=0)
        print(f"\n==========================================")
        print(f"📊 Final Testing Accuracy: {test_accuracy * 100:.2f}%")
        print(f"==========================================")
        
        print("\nYou can now download the file from the Kaggle Output section on the right side by clicking the refresh icon.")
