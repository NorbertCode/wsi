import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix
from bayes import Bayes


def parse_text(text: str, skip_word_len: int) -> list[str]:
    output = text.lower().split()

    if skip_word_len >= 1:
        return [word for word in output if len(word) > skip_word_len]
    else:
        return output


def run_experiment(bayes: Bayes, train_data,
                   test_data, skip_word_len: int) -> tuple[list[any], list[any]]:
    # Returns tuple(list[true], list[predicted])

    print('--- Training ---')

    counter = len(train_data)
    for _, row in train_data.iterrows():
        data = parse_text(row['text'], skip_word_len)
        data_class = row['label']

        bayes.train(data, data_class)

        print(f'{counter} rows left')
        counter -= 1

    print('--- Testing ---')

    true = []
    predicted = []
    counter = len(test_data)
    for _, row in test_data.iterrows():
        data = parse_text(row['text'], skip_word_len)
        data_class = row['label']

        prediction = bayes.predict(data)

        true.append(data_class)
        predicted.append(prediction)

        print(f'{counter} rows left')
        counter -= 1

    return true, predicted


def plot_confusion_matrix(true: list[any], predicted: list[any],
                          title_suffix: str = '', file_suffix: str = ''):
    confusion_matrix_display = ConfusionMatrixDisplay(
        confusion_matrix=confusion_matrix(true, predicted)
    )

    confusion_matrix_display.plot()
    plt.title(f'Confusion Matrix {title_suffix}')
    plt.savefig(f'results/confusion_matrix{file_suffix}')
    plt.clf()


def plot_top_words(bayes: Bayes, data_class: str, n: int,
                   title_suffix: str = '', file_suffix: str = ''):
    top_features, top_counts = bayes.get_top_class(data_class, n)

    plt.bar(top_features, top_counts)
    plt.title(f'Top words in {data_class} {title_suffix}')
    plt.xlabel('Word')
    plt.ylabel('Count')
    plt.savefig(f'results/top_{n}_{data_class}{file_suffix}')
    plt.clf()


df = pd.read_csv('spam_cleaned.csv')
train, test = train_test_split(df, test_size=0.2)

bayes = Bayes()

true, predicted = run_experiment(bayes, train, test, 0)

plot_confusion_matrix(true, predicted)
plot_top_words(bayes, 'spam', 10)
plot_top_words(bayes, 'ham', 10)

bayes.clear()

true, predicted = run_experiment(bayes, train, test, 2)

title_suffix = 'with words <= 2 length skipped'
file_suffix = '_skipped'
plot_confusion_matrix(true, predicted, title_suffix, file_suffix)
plot_top_words(bayes, 'spam', 10, title_suffix, file_suffix)
plot_top_words(bayes, 'ham', 10, title_suffix, file_suffix)
