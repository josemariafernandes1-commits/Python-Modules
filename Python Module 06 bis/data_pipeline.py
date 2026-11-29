from abc import ABC, abstractmethod
from typing import Any, Protocol


class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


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

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc in self.reg_proc:
            output_list: list[tuple[int, str]] = []
            count = min(proc.remaining(), nb)
            for _ in range(count):
                output_list.append(proc.output())
            plugin.process_output(output_list)


class CSVExportPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        tuple_list: list[str] = []
        for _, content in data:
            tuple_list.append(content)
        joined_list = ",".join(tuple_list)
        print("CSV Output:\n"
              f"{joined_list}")


class JSONExportPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        tuple_list: list[str] = []
        for call, content in data:
            tuple_list.append(f'"item_{call}": "{content}"')
        joined = ", ".join(tuple_list)
        formatted = "{" + joined + "}"
        print("JSON Output:\n"
              f"{formatted}")


if __name__ == "__main__":
    print("=== Code Nexus - Data Pipeline ===\n")
    print("Initialize Data Stream...\n")
    data_stream = DataStream()
    data_stream.print_processors_stats()
    print()
    print("Registering Processors\n")
    data_stream.register_processor(NumericProcessor())
    data_stream.register_processor(TextProcessor())
    data_stream.register_processor(LogProcessor())
    first_batch = [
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
    print(f"Send first batch of data on stream: {first_batch}\n")
    data_stream.process_stream(first_batch)
    data_stream.print_processors_stats()
    print()
    print("Send 3 processed data from each processor to a CSV plugin:")
    csv = CSVExportPlugin()
    data_stream.output_pipeline(3, csv)
    print()
    data_stream.print_processors_stats()
    print()
    second_batch = [
        21,
        ['I love AI', 'LLMs are wonderful', 'Stay healthy'],
        [
            {'log_level': 'ERROR',
             'log_message': '500 server crash'},
            {'log_level': 'NOTICE',
             'log_message': 'Certificate expires in 10 days'}
        ],
        [32, 42, 64, 84, 128, 168],
        'World hello'
    ]
    print(f"Send another batch of data: {second_batch}")
    data_stream.process_stream(second_batch)
    print()
    data_stream.print_processors_stats()
    print()
    print("Send 5 processed data from each processor to a JSON plugin:")
    json = JSONExportPlugin()
    data_stream.output_pipeline(5, json)
    print()
    data_stream.print_processors_stats()
