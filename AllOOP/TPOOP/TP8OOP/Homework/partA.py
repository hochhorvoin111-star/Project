""" art A: Create an Abstract DataProcessor Class """

from abc import ABC, abstractmethod


class DataProcessor(ABC):
    """Abstract base class for all data processors."""

    def __init__(self, data):
        self.data = data

    @abstractmethod
    def process(self):
        """Process the data and return the result."""
        pass

    @abstractmethod
    def summary(self):
        """Return a summary of the processed data."""
        pass