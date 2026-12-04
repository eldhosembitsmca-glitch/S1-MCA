f = open("sample.txt", "r")
list1 = []
for line in f:
	list1.append(line.strip())
f.close()
print("List:", list1)
