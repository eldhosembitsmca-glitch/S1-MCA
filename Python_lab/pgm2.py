#a
list1 = [11, -21, 0, 4, 45, 66]
list2 = [i for i in list1 if i > 0]
print("Positive numbers:", list2)
#b
n = int(input("Enter a limit: "))
list1 = [i*i for i in range(1, n+1)]
print("Squares:", list1)
#c
word = input("Enter a word: ")
vowels = [i for i in word if i in "aeiou"]
print("Vowels:", vowels)
#d
word = input("Enter a word: ")
list1 = [ord(i) for i in word]
print("Ordinal values:", list1)
