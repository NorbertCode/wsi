class Node:
    def __init__(self, attribute: str, majority_class: any, is_leaf: bool = False):
        self._attribute = attribute
        self._majority_class = majority_class
        self._branches: dict[any, 'Node'] = {}
        self._is_leaf = is_leaf

    @staticmethod
    def create_leaf(class_label: any) -> 'Node':
        return Node(None, class_label, True)

    def add_branch(self, value: any, node: 'Node'):
        self._branches[value] = node

    def predict(self, data_row: dict) -> any:
        if self._is_leaf:
            return self._majority_class

        value = data_row[self._attribute]

        if value not in self._branches.keys():
            return self._majority_class

        return self._branches[value].predict(data_row)
