import numpy as np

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
            total_tools += row["tools_count"]

    return sum(total_sites) / len(total_sites)


def skeletons_by_decade(data):
    '''6. Группирует количество скелетов по десятилетиям'''
    decades = {}
    for row in data:
        decade = (row['year'] // 10) * 10
        decades[decade] = decades.get(decade, 0) + row['skeletons_count']
    return dict(sorted(decades.items()))


def avg_skeletons_per_year_and_region(data):
    total_skeletons = 0
    for row in data:
        total_skeletons += row["skeletons_count"]

    return sum(total_skeletons) / count_rows(data)


def non_Sapiens_Sapiens_count(data):
    """Количество скелетов, не принадлежащих Homo Sapiens Sapiens, в каждой строке"""
    updated_data = []
    for row in data:
        new_row = row.copy()
        non_sapiens_count = round(row["skeletons_count"] * row["non_sapiens_share_pct"] / 100)
        new_row["non_sapiens_skeletons"] = non_sapiens_count
        updated_data.append(new_row)
    return updated_data


def top_non_Sapiens_Sapiens_region(data):
    '''Регион с наибольшим количеством находок скелетов не Homo Sapiens Sapiens'''
    updated_data = non_Sapiens_Sapiens_count(data)

    best_region = ''
    best_result = -1
    for row in updated_data:
        if row["non_sapiens_skeletons"] > best_result:
            best_result = row["non_sapiens_skeletons"]
            best_region = row["region"]

    return best_region, best_result


def non_Sapiens_Sapiens_regions(data):
    '''Оставляет только строки, в которых преобладающий вид - не Homo Sapiens Sapiens'''

    updated_data = []
    for row in data:
        if row["non_sapiens_skeletons"] > 0:
            row_copy = row.copy()
            updated_data.append(row_copy)

    return updated_data

