import csv
data = {'Name': 'Anu', 'Age': 21, 'Course': 'MCA'}
f = open("students.csv", "w", newline="")
writer = csv.DictWriter(f, fieldnames=data.keys())
writer.writeheader()
writer.writerow(data)
f.close()
f = open("students.csv", "r")
reader = csv.reader(f)
for row in reader:
	print(row)
f.close()
