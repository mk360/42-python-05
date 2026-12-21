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

if __name__ == "__main__":
    lp = LogProcessor()
    tp = TextProcessor()
    np = NumericProcessor()
    text_valid = tp.validate("test")
    print(f"Text processor test 1: {text_valid}")
    arr_text_valid = tp.validate(["new string"])
    arr_invalid = tp.validate([4])
    text_invalid = tp.validate(42)
    print(f"Text processor test 2: {text_invalid}")
    print(f"Text processor test 3: {arr_text_valid}")
    print(f"Text processor test 4: {arr_invalid}")
    n_valid = np.validate(23)
    f_valid = np.validate(23.43)
    n_invalid = np.validate("é")
    print(f"Numeric processor test 1: {n_valid}")
    print(f"Numeric processor test 2: {f_valid}")
    print(f"Numeric processor test 3: {n_invalid}")
    valid_dict = dict[str, str]()
    valid_dict["key"] = "value"
    invalid_dict = dict[str, int]()
    invalid_dict["key"] = 4
    lp1 = lp.validate(valid_dict)
    lp2 = lp.validate([valid_dict])
    lp3 = lp.validate(invalid_dict)
    lp4 = lp.validate([valid_dict, invalid_dict])
    print(f"Log processor test 1: {lp1}")
    print(f"Log processor test 2: {lp2}")
    print(f"Log processor test 3: {lp3}")
    print(f"Log processor test 4: {lp4}")
    try:
        tp.ingest(42)
    except Exception:
        print("Encountered a failed ingest attempt.")
    try:
        lp.ingest(42)
    except Exception:
        print("Encountered a failed ingest attempt.")
    try:
        np.ingest("bonjour")
    except Exception:
        print("Encountered a failed ingest attempt.")
    np.ingest([2, 5, 6, 12.23])
    item = np.output()
    while item[0] != -1:
        print(f"Item #{item[0]}: {item[1]}")
        item = np.output()
    tp.ingest(["bonjour", "kebab", "ça va", "peut-être"])
    item = tp.output()
    while item[0] != -1:
        print(f"Item #{item[0]}: {item[1]}")
        item = tp.output()
    dict_dummy = dict[str, str]({
        "name": "tonion",
        "game": "granblue fantasy",
        "main_character": "narmaya"
    })
    lp.ingest(dict_dummy)
    item = lp.output()
    while item[0] != -1:
        print(f"Item #{item[0]}: {item[1]}")
        item = lp.output()

