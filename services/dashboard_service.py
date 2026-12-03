def calculate_statistics(scans):

    total = len(scans)

    high = 0
    medium = 0
    low = 0

    for scan in scans:

        level = scan[3]

        if level == "HIGH":
            high += 1

        elif level == "MEDIUM":
            medium += 1

        else:
            low += 1

    return {
        "total": total,
        "high": high,
        "medium": medium,
        "low": low
    }
