from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from load_data import count_source_rows, load_rows


PROJECT_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_DIR / "results"
CHARTS_DIR = PROJECT_DIR / "charts"


def average(numbers):
    """Найти среднее списка чисел."""
    return sum(numbers) / len(numbers)


def get_genre_sales(rows):
    """Сложить кассовые сборы отдельно для каждого жанра."""
    sales = {}

    for row in rows:
        genre = row["genre"]

        if genre not in sales:
            sales[genre] = 0

        sales[genre] += row["gross"]
    return sales


def get_year_sales(rows):
    """Сложить сборы фильмов отдельно для каждого года."""
    sales = {}
    movie_counts = {}

    for row in rows:
        year = row["year"]

        if year not in sales:
            sales[year] = 0
            movie_counts[year] = 0

        sales[year] += row["gross"]
        movie_counts[year] += 1

    return sales, movie_counts


def make_charts(rows, genre_sales, year_sales, movie_counts):
    """Построить и сохранить четыре графика."""
    CHARTS_DIR.mkdir(exist_ok=True)

    # Оставляем на графике годы, где есть хотя бы 20 фильмов.
    years = []
    average_sales = []

    for year in sorted(year_sales):
        if movie_counts[year] >= 20:
            years.append(year)
            average_sales.append(year_sales[year] / movie_counts[year] / 1_000_000)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(years, average_sales, marker="o", markersize=3)
    ax.set_title("Средние кассовые сборы по годам")
    ax.set_xlabel("Год выпуска")
    ax.set_ylabel("Сборы, млн долларов США")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "01_gross_by_year.png", dpi=160)
    plt.close(fig)

    genres = sorted(genre_sales)
    sales_in_billions = [genre_sales[genre] / 1_000_000_000 for genre in genres]

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(genres, sales_in_billions)
    ax.set_title("Кассовые сборы по жанрам")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Сборы, млрд долларов США")
    ax.set_ylim(bottom=0)
    ax.tick_params(axis="x", labelrotation=45)
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "02_gross_by_genre.png", dpi=160)
    plt.close(fig)

    scores = [row["score"] for row in rows]

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(scores, bins=18, edgecolor="black")
    ax.set_title("Оценки фильмов")
    ax.set_xlabel("Оценка")
    ax.set_ylabel("Количество фильмов")
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "03_ratings_histogram.png", dpi=160)
    plt.close(fig)

    budgets = [row["budget"] / 1_000_000 for row in rows]
    grosses = [row["gross"] / 1_000_000 for row in rows]

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.scatter(budgets, grosses, alpha=0.45)
    ax.set_title("Бюджет и кассовые сборы")
    ax.set_xlabel("Бюджет, млн долларов США")
    ax.set_ylabel("Сборы, млн долларов США")
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "04_budget_vs_gross.png", dpi=160)
    plt.close(fig)


def show_numpy(rows):
    """Показать простые примеры работы с массивами NumPy."""
    scores = np.array([row["score"] for row in rows])
    above_average = scores[scores > scores.mean()]

    table = np.array([
        [row["budget"], row["gross"]]
        for row in rows
    ])

    print("\nNumPy:")
    print("Форма массива оценок:", scores.shape)
    print("Средняя оценка:", round(float(scores.mean()), 2))
    print("Самая высокая оценка:", round(float(scores.max()), 2))
    print("Оценок выше среднего:", len(above_average))
    print("Форма таблицы бюджета и сборов:", table.shape)
    print("Первые три строки таблицы:")
    print(table[:3, :2])


def main():
    rows = load_rows()
    genre_sales = get_genre_sales(rows)
    year_sales, movie_counts = get_year_sales(rows)

    # Для сравнения годов учитываем только годы с 20 фильмами или больше.
    years_to_compare = []
    for year in year_sales:
        if movie_counts[year] >= 20:
            years_to_compare.append(year)

    best_genre = ""
    biggest_genre_sales = 0
    for genre in genre_sales:
        if genre_sales[genre] > biggest_genre_sales:
            biggest_genre_sales = genre_sales[genre]
            best_genre = genre

    best_year = years_to_compare[0]
    for year in years_to_compare:
        if year_sales[year] > year_sales[best_year]:
            best_year = year

    drama_sales = [row["gross"] for row in rows if row["genre"] == "Drama"]
    comedy_sales = [row["gross"] for row in rows if row["genre"] == "Comedy"]

    # Прибыль здесь считаем просто: сборы минус бюджет.
    profits = [row["gross"] - row["budget"] for row in rows]

    answers = [
        f"Строк в исходном CSV: {count_source_rows()}",
        f"Строк с полными нужными данными: {len(rows)}",
        f"Средние кассовые сборы фильма: {average([row['gross'] for row in rows]) / 1_000_000:.2f} млн долларов США",
        f"Жанр с наибольшими общими сборами: {best_genre} ({genre_sales[best_genre] / 1_000_000_000:.2f} млрд долларов США)",
        f"Год с наибольшими общими сборами (минимум 20 фильмов): {best_year} ({year_sales[best_year] / 1_000_000_000:.2f} млрд долларов США)",
        f"Средние сборы: драмы — {average(drama_sales) / 1_000_000:.2f} млн; комедии — {average(comedy_sales) / 1_000_000:.2f} млн долларов США",
        f"Средняя прибыль фильма (сборы минус бюджет): {average(profits) / 1_000_000:.2f} млн долларов США",
    ]

    RESULTS_DIR.mkdir(exist_ok=True)
    answers_text = "\n".join(answers) + "\n"
    (RESULTS_DIR / "answers.txt").write_text(answers_text, encoding="utf-8")

    print(answers_text)
    make_charts(rows, genre_sales, year_sales, movie_counts)
    show_numpy(rows)


if __name__ == "__main__":
    main()
