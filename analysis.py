"""
Анализ данных о продажах интернет-магазина.

Датасет: data/sales_data.csv (400 заказов за 2025 год)
Колонки: order_id, date, category, product, region, quantity, price

Что делает скрипт:
1. Загружает данные и считает выручку по каждому заказу (quantity * price)
2. Строит и сохраняет 3 графика в папку charts/:
   - выручка по категориям товаров
   - динамика продаж по месяцам
   - топ-5 регионов по выручке
3. Выводит в консоль сводную статистику

Запуск: python analysis.py
Требуется: pip install pandas matplotlib
"""

import os

import matplotlib.pyplot as plt
import pandas as pd

DATA_PATH = os.path.join("data", "sales_data.csv")
CHARTS_DIR = "charts"


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH, parse_dates=["date"])
    df["revenue"] = df["quantity"] * df["price"]
    df["month"] = df["date"].dt.to_period("M").astype(str)
    return df


def print_summary(df: pd.DataFrame) -> None:
    print("=== Общая сводка ===")
    print(f"Всего заказов: {len(df)}")
    print(f"Общая выручка: {df['revenue'].sum():,.0f} тенге")
    print(f"Средний чек: {df['revenue'].mean():,.0f} тенге")
    print(f"Период: {df['date'].min().date()} — {df['date'].max().date()}")
    print()

    print("=== Выручка по категориям ===")
    by_category = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
    print(by_category.to_string())
    print()

    print("=== Топ-5 регионов по выручке ===")
    by_region = df.groupby("region")["revenue"].sum().sort_values(ascending=False).head(5)
    print(by_region.to_string())
    print()

    print("=== Самый популярный товар (по кол-ву проданных штук) ===")
    top_product = df.groupby("product")["quantity"].sum().idxmax()
    print(top_product)


def make_charts(df: pd.DataFrame) -> None:
    os.makedirs(CHARTS_DIR, exist_ok=True)

    # 1. Выручка по категориям
    by_category = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
    plt.figure(figsize=(7, 5))
    by_category.plot(kind="bar", color="#4C72B0")
    plt.title("Выручка по категориям товаров")
    plt.ylabel("Выручка, тенге")
    plt.xlabel("Категория")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "revenue_by_category.png"), dpi=120)
    plt.close()

    # 2. Динамика продаж по месяцам
    by_month = df.groupby("month")["revenue"].sum().sort_index()
    plt.figure(figsize=(8, 5))
    by_month.plot(kind="line", marker="o", color="#55A868")
    plt.title("Динамика выручки по месяцам (2025)")
    plt.ylabel("Выручка, тенге")
    plt.xlabel("Месяц")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "revenue_by_month.png"), dpi=120)
    plt.close()

    # 3. Топ-5 регионов
    by_region = df.groupby("region")["revenue"].sum().sort_values(ascending=False).head(5)
    plt.figure(figsize=(7, 5))
    by_region.plot(kind="barh", color="#C44E52")
    plt.title("Топ-5 регионов по выручке")
    plt.xlabel("Выручка, тенге")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "top_regions.png"), dpi=120)
    plt.close()

    print(f"\nГрафики сохранены в папку '{CHARTS_DIR}/'")


def main() -> None:
    df = load_data()
    print_summary(df)
    make_charts(df)


if __name__ == "__main__":
    main()
