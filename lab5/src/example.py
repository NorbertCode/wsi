import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from neural_network import NeuralNetwork
import util

# This is a minimal test to check if it actually works
# It uses a very small sample and trains on it repeatedly
# That way it gets (or close to) 100% accuracy on that same dataset

ATTEMPTS = 1000

df = pd.read_csv("wsi5-25Z_dataset.csv")

X = df.drop("quality", axis=1)
y = df["quality"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

nn = NeuralNetwork(
    [11, 12, 10, 10],
    0.01,
    util.square_error,
    util.square_error_derivative,
    util.sigmoid,
    util.sigmoid_derivative
)

for attempt in range(ATTEMPTS):
    print(f'training: {attempt}/{ATTEMPTS}')
    for i in range(5):
        input_layer_values = np.array(X_train.iloc[i].tolist())

        # Correct values is what the output vector should look like
        # In this case it's something like [0, 0, 0, 1, 0, ...]
        correct_values = np.zeros((10, 1))
        correct_values[y_train.iloc[i]] = 1

        nn.train(input_layer_values, correct_values)

correct = 0
total = 0
for attempt in range(100):
    for i in range(5):
        input_layer_values = np.array(X_train.iloc[i].tolist())

        correct_values = np.zeros((10, 1))
        correct_values[y_train.iloc[i]] = 1

        prediction = nn.predict(input_layer_values)
        predicted_index = np.argmax(prediction)

        if predicted_index == y_train.iloc[i]:
            correct += 1
        total += 1

        print(f'predicting: {attempt}/{ATTEMPTS}')
        print(f'prediction: {predicted_index}, correct: {y_train.iloc[i]}')

print(correct, total)
