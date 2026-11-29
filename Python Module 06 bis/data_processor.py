from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.str_list: list[str] = []
        self.counter: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        ...

    @abstractmethod
    def ingest(self, data: Any) -> None:
        ...

    def output(self) -> tuple[int, str]:
        if not self.str_list:
            raise IndexError("Nothing to output")
        item = self.str_list.pop(0)
        current = self.counter
        self.counter += 1
        return (current, item)


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, int | float):
            return True
        if isinstance(data, list):
            for unit in data:
                if not isinstance(unit, int | float):
                    return False
            return True
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        if isinstance(data, list):
            for unit in data:
                self.str_list.append(str(unit))
        else:
            self.str_list.append(str(data))


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            for unit in data:
                if not isinstance(unit, str):
                    return False
            return True
        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper string data")
        if isinstance(data, list):
            for unit in data:
                self.str_list.append(unit)
        else:
            self.str_list.append(data)


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            return self.validate_helper(data)
        if isinstance(data, list):
            for entry in data:
                if not self.validate_helper(entry):
                    return False
            return True
        return False

    def validate_helper(self, data: Any) -> bool:
        if not isinstance(data, dict):
            return False
        if "log_level" not in data or "log_message" not in data:
            return False
        for key, value in data.items():
            if not isinstance(key, str) or not isinstance(value, str):
                return False
        return True

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        if isinstance(data, list):
            for unit in data:
                self.str_list.append(f"{unit['log_level']}: "
                                     f"{unit['log_message']}")
        else:
            log = data["log_level"]
            prompt = data["log_message"]
            self.str_list.append(f"{log}: {prompt}")


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===\n")
    print("Testing Numeric Processor...")
    num_proc = NumericProcessor()
    print(f"Trying to validate input '42': {num_proc.validate(42)}")
    print(f"Trying to validate input 'Hello': {num_proc.validate("Hello")}")
    print("Test invalid ingestion of string 'foo' without prior validation:")
    try:
        num_proc.ingest("foo")
    except ValueError as e:
        print(f"Got exception: {e}")
    print("Processing data: [1, 2, 3, 4, 5]")
    num_array: list[int | float] = [1, 2, 3, 4, 5]
    num_proc.ingest(num_array)
    print("Extracting 3 values...")
    for _ in range(3):
        extracted = num_proc.output()
        print(f"Numeric value {extracted[0]}: {extracted[1]}")
    print()
    print("Testing Text Processor...")
    str_proc = TextProcessor()
    print(f"Trying to validate input '42': {str_proc.validate(42)}")
    print("Processing data: ['Hello', 'Nexus', 'World']")
    str_array: list[str] = ['Hello', 'Nexus', 'World']
    str_proc.ingest(str_array)
    print("Extracting 1 value...")
    for _ in range(1):
        extracted = str_proc.output()
        print(f"Text value {extracted[0]}: {extracted[1]}")
    print()
    print("Testing Log Processor...")
    log_proc = LogProcessor()
    print(f"Trying to validate input 'Hello': {log_proc.validate("Hello")}")
    print("Processing data: [{'log_level': 'NOTICE', "
          "'log_message': 'Connection to server'}, "
          "{'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}]")
    log_array = [
        {'log_level': 'NOTICE', 'log_message': 'Connection to server'},
        {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'},
    ]
    log_proc.ingest(log_array)
    print("Extracting 2 values...")
    for _ in range(2):
        extracted = log_proc.output()
        print(f"Log entry {extracted[0]}: {extracted[1]}")
