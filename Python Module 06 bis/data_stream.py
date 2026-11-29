from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    name: str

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

    def remaining(self) -> int:
        return len(self.str_list)

    def total(self) -> int:
        return len(self.str_list) + self.counter


class NumericProcessor(DataProcessor):
    name = "Numeric Processor"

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
    name = "Text Processor"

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
    name = "Log Processor"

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


class DataStream:
    def __init__(self) -> None:
        self.reg_proc: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.reg_proc.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for element in stream:
            trigger = False
            for proc in self.reg_proc:
                if proc.validate(element):
                    proc.ingest(element)
                    trigger = True
                    break
            if not trigger:
                print("DataStream error - Can't process "
                      f"element in stream: {element}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if not self.reg_proc:
            print("No processor found, no data")
        for proc in self.reg_proc:
            print(f"{proc.name}: total {proc.total()} items processed, "
                  f"remaining {proc.remaining()} on processor")


if __name__ == "__main__":
    print("=== Code Nexus - Data Stream ===\n")
    print("Initialize Data Stream...")
    data_stream = DataStream()
    data_stream.print_processors_stats()
    print()
    print("Registering Numeric Processor\n")
    num_proc = NumericProcessor()
    data_stream.register_processor(num_proc)
    stream = [
        'Hello world',
        [3.14, -1, 2.71],
        [
            {'log_level': 'WARNING',
             'log_message': 'Telnet access! Use ssh instead'},
            {'log_level': 'INFO',
             'log_message': 'User wil is connected'}
        ],
        42,
        ['Hi', 'five']
    ]
    print(f"Send first batch of data on stream: {stream}")
    data_stream.process_stream(stream)
    data_stream.print_processors_stats()
    print()
    print("Registering other data processors")
    str_proc = TextProcessor()
    log_proc = LogProcessor()
    data_stream.register_processor(str_proc)
    data_stream.register_processor(log_proc)
    print("Send the same batch again")
    data_stream.process_stream(stream)
    data_stream.print_processors_stats()
    print()
    print("Consume some elements from the data processors: "
          "Numeric 3, Text 2, Log 1")
    for _ in range(3):
        num_proc.output()
    for _ in range(2):
        str_proc.output()
    for _ in range(1):
        log_proc.output()
    data_stream.print_processors_stats()
