import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from neural_network import NeuralNetwork
from optimizers import Adam
import util

ATTEMPTS = 100
df = pd.read_csv("../wsi5-25Z_dataset.csv")

X = df.drop("quality", axis=1)
y = df["quality"]

X = (X - X.mean()) / X.std()

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

opt = Adam(learning_rate=0.001, l2=0.01)

nn = NeuralNetwork(
    [11, 32, 16, 10],
    opt,
    util.cross_entropy,
    util.cross_entropy_derivative,
    util.sigmoid,
    util.sigmoid_derivative
)

for attempt in range(ATTEMPTS):
    for i in range(5):
        input_layer_values = np.array(X_train.iloc[i].tolist()).reshape(-1, 1)
        correct_values = np.zeros((10, 1))
        correct_values[int(y_train.iloc[i])] = 1
        nn.train(input_layer_values, correct_values)

correct = 0
total = 0
for i in range(5):
    input_layer_values = np.array(X_train.iloc[i].tolist()).reshape(-1, 1)
    prediction = nn.predict(input_layer_values, training=False)
    predicted_index = np.argmax(prediction)

    if predicted_index == int(y_train.iloc[i]):
        correct += 1
    total += 1

    print(f'prediction: {predicted_index}, correct: {y_train.iloc[i]}')

print(correct, total)