"""Simple CLI entrypoint for the `app` package.

Run with: `python -m app [name]`
"""
import sys
from . import hello


def main(argv=None):
    argv = argv if argv is not None else sys.argv[1:]
    name = argv[0] if len(argv) >= 1 else "World"
    print(hello(name))


if __name__ == "__main__":
    main()
