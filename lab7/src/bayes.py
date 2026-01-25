class Bayes:
    def __init__(self):
        self._data: dict[any, dict[any, int]] = {}  # { class: { feature: count } }
        self._data_counts: dict[any, int] = {}
        self._vocabulary: set[any] = set()

    def train(self, data_sample: list[any], data_class: any):
        self._data_counts[data_class] = self._data_counts.get(data_class, 0) + 1

        if data_class not in self._data:
            self._data[data_class] = {}

        for feature in data_sample:
            self._data[data_class][feature] = self._data[data_class].get(feature, 0) + 1
            self._vocabulary.add(feature)

    def predict(self, data_sample: list[any]) -> any:
        total_data = sum(self._data_counts.values())

        class_probabilities = {
            data_class: amount / total_data
            for data_class, amount in self._data_counts.items()
        }

        for feature in data_sample:
            for data_class in class_probabilities.keys():
                feature_in_class_count = self._data.get(data_class).get(feature, 0)
                class_features_count = sum(self._data.get(data_class).values())

                probability = (feature_in_class_count + 1) / (class_features_count + len(self._vocabulary))

                class_probabilities[data_class] *= probability

        return max(class_probabilities, key=class_probabilities.get)

    def get_top_class(self, data_class: any, n: int) -> tuple[list[any], list[int]]:
        # Returns tuple (list[feature], list[feature_count])

        features = sorted(self._data[data_class], key=self._data[data_class].get, reverse=True)[:n]
        feature_counts = [self._data[data_class][feature] for feature in features]

        return (features, feature_counts)

    def clear(self):
        self._data.clear()
        self._data_counts.clear()
        self._vocabulary.clear()
