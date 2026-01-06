import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


def load_and_preprocess_data(file_path, test_size=0.2, val_size=0.2):
    """
    Loads wine dataset, scales features, and splits into Train, Val, and Test sets.
    """
    df = pd.read_csv(file_path)

    X = df.drop("quality", axis=1).values
    y = df["quality"].values

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    unique_qualities = sorted(np.unique(y))
    quality_map = {val: i for i, val in enumerate(unique_qualities)}
    y_mapped = np.array([quality_map[val] for val in y])

    relative_val_size = val_size / (1 - test_size)

    X_train_val, X_test, y_train_val, y_test = train_test_split(
        X_scaled, y_mapped, test_size=test_size, stratify=y_mapped, random_state=42
    )

    X_train, X_val, y_train, y_val = train_test_split(
        X_train_val, y_train_val, test_size=relative_val_size, stratify=y_train_val, random_state=42
    )

    num_classes = len(unique_qualities)

    def to_one_hot(y_arr):
        one_hot = np.zeros((y_arr.size, num_classes))
        one_hot[np.arange(y_arr.size), y_arr] = 1
        return [oh.reshape(-1, 1) for oh in one_hot]

    X_train = [x.reshape(-1, 1) for x in X_train]
    X_val = [x.reshape(-1, 1) for x in X_val]
    X_test = [x.reshape(-1, 1) for x in X_test]

    return (
        (X_train, to_one_hot(y_train)),
        (X_val, to_one_hot(y_val)),
        (X_test, to_one_hot(y_test)),
        num_classes
    )