class IncorrectInputLayerSizeError(Exception):
    def __init__(self, given_size: int, expected_size: int):
        message = f'Received input layer of size {given_size}, expected {expected_size}'
        super().__init__(message)
