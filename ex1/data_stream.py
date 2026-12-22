from abc import ABC, abstractmethod
import typing

class DataProcessor(ABC):
    _output_count = 0
    _data: list[str] = []

    @abstractmethod
    def validate(self, data: typing.Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: typing.Any) -> None:
        pass

    
    def output(self) -> tuple[int, str]:
        if len(self._data):
            obtained_item = (self._output_count,
                            self._data.pop(0))
            self._output_count += 1
            return obtained_item
        return (-1, "")


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()
        self._data = []
        self._output_count = 0
 
    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, list):
            items = typing.cast(list[object], data)
            for item in items:
                if not isinstance(item, str):
                    return False
            return True
        else:
            return isinstance(data, str)


    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError
        if isinstance(data, list):
            i = 0
            while i < len(data):
                self._data.append(str(data[i]))
                i += 1
        else:
            self._data.append(str(data))


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()
        self._data = []
        self._output_count = 0

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, list):
            items = typing.cast(list[object], data)
            for item in items:
                is_int = isinstance(item, int)
                is_float = isinstance(item, float)
                if not is_int and not is_float:
                    return False
            return True
        else:
            is_int = isinstance(data, int)
            is_float = isinstance(data, float)
            return is_int or is_float


    def ingest(self, data: float | int | list[float] | list[int]) -> None:
        if not self.validate(data):
            raise ValueError
        if isinstance(data, list):
            i = 0
            while i < len(data):
                self._data.append(str(data[i]))
                i += 1
        else:
            self._data.append(str(data))


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()
        self._data = []
        self._output_count = 0


    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, list):
            items = typing.cast(list[object], data)
            for item in items:
                item_dict = typing.cast(dict[str, typing.Any], item)
                for el in item_dict:
                    value_is_string = isinstance(item_dict[el], str)
                    if not value_is_string:
                        return False
            return True
        else:
            item_dict = typing.cast(dict[str, typing.Any], data)
            for el in item_dict:
                value_is_string = isinstance(item_dict[el], str)
                if not value_is_string:
                    return False
            return True

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        # subject isn't clear whether i should append
        # keys AND values or just the values,
        # so i'll append both
        if not self.validate(data):
            raise ValueError
        if isinstance(data, list):
            i = 0
            while i < len(data):
                current_dict = data[i]
                for key in current_dict.keys():
                    self._data.append(key)
                    self._data.append(str(current_dict[key]))
                i += 1
        else:
            current_dict = data
            for key in current_dict.keys():
                self._data.append(key)
                self._data.append(str(current_dict[key]))