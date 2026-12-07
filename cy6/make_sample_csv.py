# helper: creates students.csv used by q5 and q6
import csv

rows = [
    ["roll", "name", "course", "marks"],
    ["1", "Anu", "BCA", "85"],
    ["2", "Ravi", "BCA", "78"],
    ["3", "Meera", "BCom", "92"],
]
with open("students.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)
print("students.csv created")
