#------------TEXT MESSAGE ANALYZER---------
a = input("Enter a paragraph: ")
a = a.lower()
for i in ".,!?;:'\"()-":
    a = a.replace(i, "")
words = a.split()
print("Total words:", len(words))
unique = set(words)
print("Unique words:", len(unique))
frequency = {}
for i in words:
    if i in frequency:
        frequency[i] = frequency[i] + 1
    else:
        frequency[i] = 1
print("Frequency:", frequency)
new = {}
for i in frequency:
    if i != "is" and i != "and":
        new[i] = frequency[i]
most = ""
count = 0
for i in new:
    if new[i] > count:
        count = new[i]
        most = i
print("Most frequent word:", most, "(", count, "times)")
once = []
for i in frequency:
    if frequency[i] == 1:
        once.append(i)
once.sort()
print("Words occurring once:", once)
