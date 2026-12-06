import argparse
import pandas as pd


def parse_args():
    """Читает аргументы командной строки."""
    parser = argparse.ArgumentParser(description="CSV → Excel")
    parser.add_argument("--input", required=True, help="путь к CSV-файлу")
    parser.add_argument("--output", required=True, help="путь к Excel-файлу")
    return parser.parse_args()

def read_csv(path):
    """Читает CSV-файл и возвращает DataFrame."""
    return pd.read_csv(path)


def save_excel(df, path):
    """Сохраняет DataFrame в Excel-файл."""
    df.to_excel(path, index=False)

def main():
    args = parse_args()
    df = read_csv(args.input)
    save_excel(df, args.output)
    print(f"Готово: {args.output}")


if __name__ == "__main__":
    main()