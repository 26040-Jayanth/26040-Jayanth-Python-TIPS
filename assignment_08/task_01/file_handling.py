"""."""
import mmap
import os
from pathlib import Path


class AdvanceFileOps:
    """This class contains methods to implement advances file ops.

    This class contains methods to implement advanced file operations using
    different methods.
    """
    def __init__(self, filepath: str) -> None:
        """Initializes the class with the data provided by the user.

        This function initialises the class instance whenever an object is
        created from this class

        Args:
            filepath (str): holds the path of the file
        """
        self.filepath = filepath

    def read_file(self) -> list[str]:
        """."""
        buffer_size = self.optimize_buffer()
        with Path(self.filepath).open("r", buffer_size) as file:
            data = file.readlines()
        print("Read successful")  # noqa: T201
        return data

    def write_file(self, data: str) -> None:
        """."""
        buffer = self.optimize_buffer() if Path(self.filepath).exists() else -1
        with Path(self.filepath).open("a", buffer) as file:
            file.write(data)
        print("File write successful")  # noqa: T201

    def handle_large_file(self) -> None:
        """."""
        try:
            op = input("Do you wish to read/write? (r / w): ")
            if (op == "r"):
                with Path.open(self.filepath, "r+b") as file:
                    read_op = input("Do you wish to read or search (r/s): ")
                    if (read_op == "r"):
                        data = mmap.mmap(file.fileno(), 0)
                        print(data[::])  # noqa: T201
                    elif (read_op == "f"):
                        target = input("Enter the word to find: ")
                        pos = data.find(target.encode())
                        if pos != -1:
                            print(f"Target found at position:{pos}")
                        else:
                            print("Target text not found!")  # noqa: T201
                    else:
                        print("Choose from read/search!")  # noqa: T201
            elif (op == "w"):
                with Path.open(self.filepath, "w+b") as file:
                    w_data = input("Enter the data to overwrite from start")
                    w_data.encode()
                    data = mmap.mmap(file.fileno(), 0)
                    data[:len(w_data)] = w_data
                    print("Write complete!")  # noqa: T201
            else:
                print("Enter a valid option from read/write")  # noqa: T201
        except ValueError:
            print("Choose right from read/write! not numbers")  # noqa: T201

    def optimize_buffer(self) -> int:
        """."""
        file_size = os.path.getsize(self.filepath)  # noqa: PTH202
        if (file_size < 1024):  # noqa: PLR2004
            return 512
        elif (file_size < 1024 * 1024):  # noqa: RET505
            return 4068
        elif (file_size < 10 * 1024 * 1024):
            return 8168
        else:
            return 16384
        return 4068


class LogAggregator(AdvanceFileOps):
    """Class to aggregate content of available text files.

    This class inherits the AdvFileOps class and aggregates all the content in
    the files present in the sub directories in a single file.
    """
    def __init__(self, log_dir: str) -> None:
        """Initialize funcion.

        This init function initializes the variables when an instance of a
        class object is created.

        Args:
            log_dir (str): holds the directory of the directory to be walked
            through.
        """
        self.log_dir = log_dir

    def aggregate_logs(self) -> None:
        """Aggregation funcion.

        This function walks through the path provided and fetches the text
        files to finally write them on a single file.
        """
        try:
            output_path = Path.cwd() / "assignment_08" / "task_01" / "agg.txt"
            for root, _, files in os.walk(self.log_dir):
                for f in files:
                    f_path = Path(root) / f
                    if f_path.suffix != ".txt":
                        continue

                    self.filepath = f_path

                    try:
                        data = self.read_file()
                    except FileNotFoundError:
                        print(f"Read failed: {f_path}")
                        continue

                    self.filepath = Path(output_path)

                    try:
                        print(f"Writing to: {output_path}")
                        print(f"Parent exists: {Path(output_path).parent}")
                        print(f"File exists: {Path(output_path).exists()}")
                        self.write_file(" ".join(data))
                    except FileNotFoundError:
                        print(f"Write failed: {output_path}")
        except FileNotFoundError:
            print("Invalid filepath!")  # noqa: T201


if __name__ == "__main__":
    print("STAGE I")  # noqa: T201
    print("Welcome to Advanced file operations\n")  # noqa: T201
    print("1. Read file\n2. Write file\n3. Large-sized File Handling\n")
    operation = input("Enter the operation to perform: ").strip()
    operation.lower()
    if (operation == "read file"):
        path = input("Enter the path of the file: ")
        ops = AdvanceFileOps(Path(path))
        if (Path.exists(Path(path))):
            ops.read_file()
    elif (operation == "write file"):
        path = input("Enter the path of the file: ")
        ops = AdvanceFileOps(Path(path))
        if (Path.exists(Path(path))):
            ops.write_file()
    elif (operation == "large-sized file handling"):
        path = input("Enter the path of the file: ")
        ops = AdvanceFileOps(Path(path))
        if (Path.exists(Path(path))):
            ops.handle_large_file()
    else:
        print("Enter a valid operation!")  # noqa: T201
    print("DO you wish to continue executing data aggregation?")  # noqa: T201
    print("STAGE II")  # noqa: T201
    print("Aggregation Function\n")  # noqa: T201
    agg_path = input("Enter the path to walk and read files: ")
    log_agg = LogAggregator(agg_path)
    log_agg.aggregate_logs()
