import seaborn as sns
import matplotlib.pyplot as plt
from util import cross_entropy
from sklearn.metrics import confusion_matrix
import numpy as np


def plot_comparison(histories, filename: str):
    """
    Plots a comparison of validation accuracy for all conducted experiments.
    """
    plt.figure(figsize=(12, 7))

    for name, hist in histories.items():
        # Plotting validation accuracy for each experiment
        plt.plot(hist['val_acc'], label=f'{name} (Max: {max(hist["val_acc"]):.4f})')

    plt.title('Comparison of Model Accuracy Across Experiments', fontsize=14)
    plt.xlabel('Epoch', fontsize=12)
    plt.ylabel('Validation Accuracy', fontsize=12)
    plt.legend(loc='lower right')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.savefig(f'../results/{filename}')


def plot_confusion_matrix(network, X_test, y_test, class_names, filename: str):
    """
    Generates a heatmap of the confusion matrix.
    """
    y_pred = []
    y_true = []

    for i in range(len(X_test)):
        pred = network.predict(X_test[i].reshape(-1, 1), training=False)
        y_pred.append(np.argmax(pred))

        if isinstance(y_test[i], (np.ndarray, list)):
            y_true.append(np.argmax(y_test[i]))
        else:
            y_true.append(int(y_test[i]))

    cm = confusion_matrix(y_true, y_pred)

    plt.figure(figsize=(10, 8))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=class_names, yticklabels=class_names)
    plt.title('Confusion Matrix - Wine Quality Classification')
    plt.ylabel('Actual Quality')
    plt.xlabel('Predicted Quality')
    plt.savefig(f'../results/{filename}')


def run_experiment(name, nn, train_data, val_data, epochs=50):
    """
    Executes a training session and logs metrics for analysis.
    """
    X_train, y_train = train_data
    X_val, y_val = val_data

    history = {
        'train_loss': [],
        'val_loss': [],
        'train_acc': [],
        'val_acc': []
    }

    print(f"\nStarting Experiment: {name}")

    for epoch in range(epochs):
        epoch_losses = []

        for i in range(len(X_train)):
            nn.train(X_train[i].reshape(-1, 1), y_train[i].reshape(-1, 1))

            if i % 100 == 0:
                p = nn.predict(X_train[i].reshape(-1, 1), training=False)
                loss = cross_entropy(p, y_train[i].reshape(-1, 1))
                epoch_losses.append(loss)

        t_acc = calculate_accuracy(nn, X_train, y_train)
        v_acc = calculate_accuracy(nn, X_val, y_val)

        history['train_acc'].append(t_acc)
        history['val_acc'].append(v_acc)
        history['train_loss'].append(np.mean(epoch_losses))

        if epoch % 10 == 0:
            print(f"Epoch {epoch}/{epochs} | Val Accuracy: {v_acc:.4f} | Loss: {history['train_loss'][-1]:.4f}")

    print(f"Experiment '{name}' completed.")
    return history


def calculate_accuracy(network, X, y):
    """
    Calculates the accuracy of the neural network on a given dataset.
    Returns a value between 0 and 1.
    """
    correct = 0
    total = len(X)

    for i in range(total):
        input_data = X[i].reshape(-1, 1)

        prediction = network.predict(input_data, training=False)

        predicted_class = np.argmax(prediction)

        if isinstance(y[i], (np.ndarray, list)):
            actual_class = np.argmax(y[i])
        else:
            actual_class = int(y[i])

        if predicted_class == actual_class:
            correct += 1

    return correct / total
