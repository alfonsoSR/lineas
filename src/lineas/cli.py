from argparse import ArgumentParser
from importlib import metadata


class LineasParser(ArgumentParser):

    def __init__(self) -> None:

        super().__init__(
            prog="lineas",
            description="Command line interface for lineas",
        )

        self.add_argument(
            "--version",
            help="Show installed version of the library",
            action="store_true",
        )

        return None


def lineas_cli() -> None:

    arguments = LineasParser().parse_args()
    if arguments.version:
        print(f"lineas {metadata.version('lineas')}")

    return None
