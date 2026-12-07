
def attendance_percentage(present, total):
    if total <= 0:
        raise ValueError("Total must be positive")

    if not 0 <= present <= total:
        raise ValueError("Invalid attendance count")

    return (present / total) * 100


records = [
    {"name": "Student A", "present": 18, "total": 20},
    {"name": "Student B", "present": 14, "total": 20},
    {"name": "Student C", "present": 0, "total": 20}
]

for record in records:
    rate = attendance_percentage(record["present"], record["total"])

    status = "Eligible" if rate >= 75 else "Not Eligible"

    print(record["name"], round(rate, 1), "%", status)
