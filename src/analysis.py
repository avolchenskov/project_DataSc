import os
import numpy as np
import matplotlib.pyplot as plt
from load_data import load_csv


def count_rows(data):
    '''1. Число строк в дата сете'''
    return len(data)


def total_skeletons(data):
    '''2. Суммарное число скелетов'''
    return sum(row["skeletons_count"] for row in data)


def top_region_by_skeletons(data):
    '''3. Находит регион с наибольшим количеством скелетов'''
    totals = {}
    for row in data:
        reg = row["region"]
        totals[reg] = totals.get(reg, 0) + row["skeletons_count"]

    best_region = max(totals, key=totals.get)
    return best_region, totals[best_region]


def total_skeletons_by_regions(data):
    '''4. Вычисляет количество скелетов по регионам'''
    totals = {}
    for row in data:
        reg = row["region"]
        totals[reg] = totals.get(reg, 0) + row["skeletons_count"]

    return totals


def avg_tools_per_site(data):
    '''5. Вычисляет среднее число каменных орудий на одну стоянку'''
    total_tools = 0
    total_sites = 0
    for row in data:
        if row["sites_count"] > 0:
            total_sites += row["sites_count"]
            total_tools += row["stone_tools_count"]

    return total_tools / total_sites


def skeletons_by_decade(data):
    '''6. Группирует количество скелетов по десятилетиям'''
    decades = {}
    for row in data:
        decade = (row['year'] // 10) * 10
        decades[decade] = decades.get(decade, 0) + row['skeletons_count']
    return dict(sorted(decades.items()))


def avg_skeletons_per_year_and_region(data):
    '''7. '''
    total_skeletons = 0
    for row in data:
        total_skeletons += row["skeletons_count"]

    return total_skeletons / count_rows(data)


def non_Sapiens_Sapiens_count(data):
    """8. Количество скелетов, не принадлежащих Homo Sapiens Sapiens, в каждой строке"""
    updated_data = []
    for row in data:
        new_row = row.copy()
        non_sapiens_count = round(row["skeletons_count"] * row["non_sapiens_share_pct"] / 100)
        new_row["non_sapiens_skeletons"] = non_sapiens_count
        updated_data.append(new_row)
    return updated_data


def top_non_Sapiens_Sapiens_region(data):
    '''9. Регион с наибольшим количеством находок скелетов не Homo Sapiens Sapiens'''
    updated_data = non_Sapiens_Sapiens_count(data)

    totals = {}
    for row in updated_data:
        reg = row["region"]
        totals[reg] = totals.get(reg, 0) + row["non_sapiens_skeletons"]

    best_region = max(totals, key=totals.get)
    return best_region, totals[best_region]


def non_Sapiens_Sapiens_regions(data):
    '''10. Оставляет только строки, в которых преобладающий вид - не Homo Sapiens Sapiens'''
    updated_data = []
    for row in non_Sapiens_Sapiens_count(data):
        if row["non_sapiens_skeletons"] > 0:
            row_copy = row.copy()
            updated_data.append(row_copy)

    return updated_data


def compare_regions(data, region_a="Africa", region_b="Europe"):
    '''11. Сравнение двух регионов по числу скелетов'''
    totals = total_skeletons_by_regions(data)
    return totals.get(region_a, 0), totals.get(region_b, 0)


def numpy_analysis(data):
    values = np.array([row["skeletons_count"] for row in data])
    print(values.shape)
    print(values.mean(), values.max())

    above_average = values[values > values.mean()]
    print(len(above_average))

    table = np.array([[row["sites_count"], row["stone_tools_count"]] for row in data])
    print(table.shape)
    print(table[:3, :2])


def create_charts(data):
    os.makedirs("charts", exist_ok=True)

    decades = skeletons_by_decade(data)
    fig, ax = plt.subplots()
    ax.plot(list(decades.keys()), list(decades.values()), marker="o")
    ax.set_title("Находки скелетов по десятилетиям")
    ax.set_xlabel("Десятилетие")
    ax.set_ylabel("Количество скелетов")
    fig.savefig("charts/by_decade.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    regions = total_skeletons_by_regions(data)
    fig, ax = plt.subplots()
    ax.bar(list(regions.keys()), list(regions.values()))
    ax.set_ylim(bottom=0)
    ax.set_title("Скелеты по регионам")
    ax.set_xlabel("Регион")
    ax.set_ylabel("Количество скелетов")
    fig.savefig("charts/by_region.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    tools = [row["stone_tools_count"] for row in data]
    fig, ax = plt.subplots()
    ax.hist(tools, bins=15)
    ax.set_title("Распределение каменных орудий")
    ax.set_xlabel("Количество орудий")
    ax.set_ylabel("Частота")
    fig.savefig("charts/tools_hist.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    sites = [row["sites_count"] for row in data]
    fig, ax = plt.subplots()
    ax.scatter(sites, tools)
    ax.set_title("Стоянки и каменные орудия")
    ax.set_xlabel("Количество стоянок")
    ax.set_ylabel("Количество орудий")
    fig.savefig("charts/sites_tools_scatter.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    data = load_csv("data/source.csv")

    best_region, best_region_count = top_region_by_skeletons(data)
    decades = skeletons_by_decade(data)
    africa_cnt, europe_cnt = compare_regions(data, "Africa", "Europe")
    top_non_sap_reg, top_non_sap_cnt = top_non_Sapiens_Sapiens_region(data)

    lines = [
        f"Строк в файле: {count_rows(data)}",
        f"Всего скелетов: {total_skeletons(data)}",
        f"Регион с наибольшим числом скелетов: {best_region} ({best_region_count})",
        f"Скелетов в 2010-х: {decades.get(2010, 0)}",
        f"Скелетов в Африке: {africa_cnt}, в Европе: {europe_cnt}",
        f"Среднее число орудий на стоянку: {avg_tools_per_site(data):.2f}",
        f"Лидер по находкам не Homo Sapiens Sapiens: {top_non_sap_reg} ({top_non_sap_cnt})",
    ]

    result_text = "\n".join(lines)
    print(result_text)

    os.makedirs("results", exist_ok=True)
    with open("results/answers.txt", "w", encoding="utf-8") as f:
        f.write(result_text + "\n")

    numpy_analysis(data)
    create_charts(data)