import csv
with open("camera_traps.csv", encoding = "utf-8") as f_in:
     open ("df.py", "w", encoding = "utf-8", newline = "") as f_out:

reader = csv.DictReader(f_in)
writer = csv.DictWriter(f_out, fieldnames = reader.fieldnames)
writer.writeheader()
for row in reader:
    if int(row["confidence"]) >= 0.8
    writer.writerow(row)