import pandas as pd


class Dataset:
    def __init__(self, data: pd.DataFrame):
        self._data = data

    @property
    def data(self) -> pd.DataFrame:
        return self._data

    def attributes(self) -> list[str]:
        return self._data.columns.tolist()

    def length(self) -> int:
        return len(self._data)

    def subset(self, attribute_key: str, attribute_value: any) -> 'Dataset':
        return Dataset(self._data[self._data[attribute_key] == attribute_value])

    def subsets_by_attribute(self, attribute_key: str) -> list['Dataset']:
        """
        Returns a list of subsets, each element containing a dataset
        with different values of the given attribute
        """
        return [
            self.subset(attribute_key, value)
            for value in self.possible_attribute_values(attribute_key)
        ]

    def possible_attribute_values(self, attribute_key: str) -> list[any]:
        """Returns all unique values the given attribute takes"""
        return self._data[attribute_key].unique().tolist()

    def attribute_value_counts(self, attribute_key: str) -> dict[any, int]:
        """Returns counts of all values the given attribute takes"""
        return self._data[attribute_key].value_counts().to_dict()

    def remove_column(self, attribute_to_remove: str) -> 'Dataset':
        return Dataset(self._data.drop(attribute_to_remove, axis=1))
