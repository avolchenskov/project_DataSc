def count_rows(data):
    return len(data)


def total_skeletons(data):
    return sum(row["skeletons_count"] for row in data)


def top_region_by_skeletons(data):
    totals = {}
    for row in data:
        reg = row["region"]
        totals[reg] = totals.get(reg, 0) + row["skeletons_count"]

    best_region = max(totals, key=totals.get)
    return best_region, totals[best_region]


def total_skeletons_by_regions(data):
    totals = {}
    for row in data:
        reg = row["region"]
        totals[reg] = totals.get(reg, 0) + row["skeletons_count"]

    return totals


def avg_tools_per_site(data):
    """6. Вычисляет среднее число каменных орудий на одну стоянку."""
    total_tools = 0
    total_sites = 0
    for row in data:
        if row["sites_count"] > 0:
            total_sites += row["sites_count"]
            total_tools += row["tools_count"]

    return sum(total_sites) / len(totsl_sites)
