import argparse
import pandas as pd


def parse_args():
    """Читает аргументы командной строки."""
    parser = argparse.ArgumentParser(description="CSV → Excel")
    parser.add_argument("--input", required=True, help="путь к CSV-файлу")
    parser.add_argument("--output", required=True, help="путь к Excel-файлу")
    return parser.parse_args()


def main():
    args = parse_args()
    print(f"Вход: {args.input}, выход: {args.output}")


if __name__ == "__main__":
    main()