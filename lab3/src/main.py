import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.model_selection import train_test_split
from id3 import ID3Solver
from dataset import Dataset


START_TRAINING_PERCENTAGE = 60
END_TRAINING_PERCENTAGE = 80
START_DEPTH = 1
END_DEPTH = 5
TRIES = 5

value_modifications = {
    'age': (lambda age: age // (365 * 10)),
    'height': (lambda height: height // 10),
    'weight': (lambda weight: weight // 10),
    'ap_hi': (lambda ap_hi: ap_hi // 10),
    'ap_lo': (lambda ap_lo: ap_lo // 10),
}


if __name__ == '__main__':
    data = pd.read_csv(Path('data/cardio_train.csv'), sep=';')

    for attribute, func in value_modifications.items():
        data[attribute] = data[attribute].apply(func)

    for training_percentage in range(START_TRAINING_PERCENTAGE, END_TRAINING_PERCENTAGE, 10):
        plt.clf()

        total_accuracies = []
        for depth in range(START_DEPTH, END_DEPTH + 1):
            accuracies_per_depth = []

            for _ in range(TRIES):
                training_data, test_data = train_test_split(data, test_size=training_percentage / 100)

                training_dataset = Dataset(training_data)
                id3solver = ID3Solver('cardio', ['id'])

                decision_tree = id3solver.run(training_dataset, depth)

                predicted_values = []
                for __, row in test_data.iterrows():
                    prediction = decision_tree.predict(row.to_dict())
                    predicted_values.append(prediction)

                correct_values = test_data['cardio'].tolist()

                correct_predictions_sum = 0
                for predicted, correct in zip(predicted_values, correct_values):
                    if predicted == correct:
                        correct_predictions_sum += 1

                accuracy = correct_predictions_sum / len(test_data)
                print(accuracy)
                accuracies_per_depth.append(accuracy)

            total_accuracies.append(accuracies_per_depth)

        plt.boxplot(total_accuracies, label=[f'{i}' for i in range(START_DEPTH, END_DEPTH + 1)])
        plt.xlabel('Depth')
        plt.ylabel('Accuracy')
        plt.title(f'{TRIES} Tries, {training_percentage}% Training data')
        plt.savefig(Path('results/') / f'{TRIES}_{round(training_percentage)}')
