import csv
f=open("students.csv",newline="")
reader=csv.reader(f)
for row in reader:
        print(row)
