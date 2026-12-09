"""October check: is the October 2025 DNA spike a one-off?

Reads the raw NHS England sub-ICB monthly CSVs (April 2024 - September 2026)
and, for each month, prints:
  - the DNA rate (DNA / (Attended + DNA)), the same definition as the dashboard
  - the share of appointments booked more than 28 days ahead
  - the DNA rate for 28+ day bookings and for all other bookings

Usage: python october_check.py   (run inside the folder holding the CSVs)
"""
import csv, glob, datetime as dt

results = {}
for path in glob.glob("SUB_ICB_LOCATION_CSV_*.csv"):
    attended = dna = attended_28 = dna_28 = 0
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            status = row["APPT_STATUS"]
            if status not in ("Attended", "DNA"):   # exclude Unknown status
                continue
            n = int(row["COUNT_OF_APPOINTMENTS"])
            lead = " ".join(row["TIME_BETWEEN_BOOK_AND_APPT"].split())  # fix double spaces
            is_28 = lead.startswith("More than 28")
            if status == "Attended":
                attended += n
                attended_28 += n if is_28 else 0
            else:
                dna += n
                dna_28 += n if is_28 else 0
    month = dt.datetime.strptime(path[-10:-4], "%b_%y")   # e.g. Oct_25
    known, known_28 = attended + dna, attended_28 + dna_28
    results[month] = (known, dna / known, known_28 / known,
                      dna_28 / known_28, (dna - dna_28) / (known - known_28))

print("month    known_appts  DNA_rate  share_28+  DNA_28+  DNA_under_28")
for m in sorted(results):
    k, r, s, r28, rest = results[m]
    print(f"{m:%b %Y} {k:>12,}  {r:7.2%}  {s:8.1%}  {r28:7.1%}  {rest:8.2%}")
