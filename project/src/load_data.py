import csv
from pathlib import Path


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "source.csv"


def load_rows():
    """Прочитать фильмы с заполненными данными для расчётов."""
    rows = []

    with open(DATA_FILE, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["year"] == "" or row["score"] == "":
                continue
            if row["budget"] == "" or row["gross"] == "":
                continue
            if row["runtime"] == "" or row["genre"] == "":
                continue

            row["year"] = int(row["year"])
            row["score"] = float(row["score"])
            row["budget"] = float(row["budget"])
            row["gross"] = float(row["gross"])
            row["runtime"] = float(row["runtime"])
            rows.append(row)
    return rows


def count_source_rows():
    """Посчитать количество фильмов в исходном CSV."""
    count = 0

    with open(DATA_FILE, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            count += 1

    return count
