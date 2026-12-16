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