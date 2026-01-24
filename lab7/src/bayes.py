class Bayes:
    def __init__(self):
        # { class: { feature: count } }
        self._data: dict[any, dict[any, int]] = {}
        self._data_counts: dict[any, int] = {}

    def train(self, data_sample: list[any], data_class: any):
        self._data_counts[data_class] = self._data_counts.get(data_class, 0) + 1

        if data_class not in self._data:
            self._data[data_class] = {}

        for feature in data_sample:
            self._data[data_class][feature] = self._data[data_class].get(feature, 0) + 1

    def predict(self, data_sample: list[any]) -> any:
        total_data = sum(self._data_counts.values())

        class_probabilities = {
            data_class: amount / total_data
            for data_class, amount in self._data_counts.items()
        }

        for feature in data_sample:
            for data_class in class_probabilities.keys():
                if feature not in self._data.get(data_class).keys():
                    continue

                class_features_count = sum(self._data.get(data_class).values())
                feature_in_class_count = self._data.get(data_class).get(feature)

                class_probabilities[data_class] *= feature_in_class_count / class_features_count

        return max(class_probabilities, key=class_probabilities.get)
