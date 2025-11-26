from abc import ABC, abstractmethod

class Metric(ABC):
    """Base abstract metric class."""

    name: str = "Unnamed Metric"
    result = None
    question_type: str = 'unsupported'

    def __init__(self, df):
        self.df = df

    @abstractmethod
    def calculate(self):
        pass

    def __str__(self):
        return f"{self.result}"

