f = open("sample.txt", "r")

lines = f.readlines()

for i in range(len(lines)):
    if i % 2 == 0:
        print(lines[i].rstrip())

f.close()

