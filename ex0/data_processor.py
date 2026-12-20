from abc import ABC, abstractmethod
import typing

class DataProcessor(ABC):
    __output_count = 0
    @property
    @abstractmethod
    def __data(self) -> list[str]:
        return []

    @abstractmethod
    def validate(self, data: typing.Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: typing.Any) -> None:
        pass

    
    def output(self) -> tuple[int, str]:
        obtained_item = (self.__output_count, self.__data.pop())
        self.__data
        self.__output_count += 1
        return obtained_item


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()
        self.__data: list[str] = []

    def validate(self, data: typing.Any) -> bool:
        return isinstance(data, str)

    def ingest(self, data: typing.Any) -> None:
        self.__data.append(str(data))