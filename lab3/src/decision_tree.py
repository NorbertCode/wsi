class Node:
    def __init__(self, attribute: str, majority_class: any):
        self._attribute = attribute
        self._majority_class = majority_class
        self._branches: dict[any, 'Node'] = {}

    def add_branch(self, value: any, node: 'Node'):
        self._branches[value] = node

    def predict(self, data_row: dict) -> any:
        value = data_row[self._attribute]

        if value not in self._branches.keys():
            value = self._majority_class

        return self._branches[value].predict(data_row)


class LeafNode(Node):
    def __init__(self, class_label):
        self._class_label = class_label

    def predict(self, _) -> any:
        return self._class_label
