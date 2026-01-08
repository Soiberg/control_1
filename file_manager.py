import csv

def export_csv(path, data):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["energy", "stress", "sleep", "anxiety", "positive", "mood", "created_at"])
        for r in data:
            w.writerow(r[1:])

def import_csv(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        r = csv.reader(f)
        next(r)
        for row in r:
            rows.append((
                int(row[0]), int(row[1]), int(row[2]),
                int(row[3]), int(row[4]), row[5], row[6]
            ))
    return rows
