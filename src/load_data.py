import csv


def load_csv(fname):
    records = []
    with open(fname, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            records.append(
                {
                    'year': int(row['year']),
                    "region": row['region'],
                    "dominant_species": row["dominant_species"],
                    "excavations_count": int(row["excavations_count"]),
                    "sites_count": int(row["sites_count"]),
                    "skeletons_count": int(row["skeletons_count"]),
                    "non_sapiens_share_pct": float(
                        row["non_sapiens_share_pct"]
                    ),
                    "stone_tools_count": int(row["stone_tools_count"]),
                }
            )
    return records