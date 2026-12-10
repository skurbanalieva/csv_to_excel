import argparse
import logging
import pandas as pd
import sys

if sys.version_info < (3, 14):
    raise RuntimeError(f"Python 3.14+ required, you have {sys.version}")

logger = logging.getLogger(__name__)

def parse_args():
    """Читает аргументы командной строки."""
    parser = argparse.ArgumentParser(description="CSV → Excel")
    parser.add_argument("--input", required=True, help="путь к CSV-файлу")
    parser.add_argument("--output", required=True, help="путь к Excel-файлу")
    return parser.parse_args()

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%H:%M:%S",
    )

def read_csv(path):
    """Читает CSV-файл и возвращает DataFrame."""
    return pd.read_csv(path)


def save_excel(df, path):
    """Сохраняет DataFrame в Excel-файл."""
    df.to_excel(path, index=False)

def main():
    setup_logging()
    args = parse_args()
    df = read_csv(args.input)
    save_excel(df, args.output)
    logger.info("Готово: %s", args.output)


if __name__ == "__main__":
    main()