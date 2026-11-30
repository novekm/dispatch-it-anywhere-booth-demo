import sys

from . import format_notes


def main():
    print(format_notes(sys.stdin.read().splitlines()))


if __name__ == "__main__":
    main()
