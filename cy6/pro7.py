import csv
data = [
    {"name": "Anu", "age": 20, "city": "Kottayam"},
    {"name": "Ravi", "age": 21, "city": "Kochi"},
    {"name": "Meera", "age": 19, "city": "Thrissur"},
]

f=open("output.csv","w",newline="")
writer=csv.DictWriter(f,fieldnames=["name","age","city"])
writer.writeheader()
writer.writerows(data)
f.close()
print("contents of output.csv:")
f=open("output.csv","r")
for row in csv.reader(f):
   print(row)
f.close
