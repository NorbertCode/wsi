import math
from dataset import Dataset
from decision_tree import Node


class ID3Solver:
    def __init__(self, target_attribute_key: str, skipped_attributes: list[str]):
        self._target_attribute = target_attribute_key
        self._skipped_attributes = skipped_attributes

    def run(self, dataset: Dataset, depth: int):
        target_values = dataset.possible_attribute_values(self._target_attribute)
        if len(target_values) == 1:
            return Node.create_leaf(target_values[0])

        if len(dataset.attributes()) - 1 <= 0 or depth <= 0:  # -1 to account for target
            return Node.create_leaf(self._get_majority_class(dataset))

        best_attribute = ''
        best_information_gain = -math.inf

        for attribute in dataset.attributes():
            if attribute == self._target_attribute or attribute in self._skipped_attributes:
                continue

            attr_inf_gain = self._calc_information_gain(dataset, dataset.subsets_by_attribute(attribute))

            if attr_inf_gain > best_information_gain:
                best_attribute = attribute
                best_information_gain = attr_inf_gain

        tree = Node(best_attribute, self._get_majority_class(dataset))

        for value in dataset.possible_attribute_values(best_attribute):
            subset = dataset.subset(best_attribute, value)
            if subset.length() <= 0:
                tree.add_branch(value, Node.create_leaf(self._get_majority_class(dataset)))
            else:
                subtree = subset.remove_column(best_attribute)
                tree.add_branch(value, self.run(subtree, depth - 1))

        return tree

    def _get_majority_class(self, dataset: Dataset) -> any:
        target_value_counts = dataset.attribute_value_counts(self._target_attribute)
        return max(target_value_counts, key=target_value_counts.get)

    def _calc_entropy(self, dataset: Dataset) -> float:
        target_value_counts = dataset.attribute_value_counts(self._target_attribute)
        sum_values = sum(target_value_counts.values())

        entropy = 0
        for value in target_value_counts.values():
            entropy += (value / sum_values) * math.log(value / sum_values, 2)

        return -entropy

    def _calc_information_gain(self, dataset: Dataset, subsets: list[Dataset]) -> float:
        entropies_sum = 0

        for subset in subsets:
            entropies_sum += (subset.length() / dataset.length()) * self._calc_entropy(subset)

        return self._calc_entropy(dataset) - entropies_sum
