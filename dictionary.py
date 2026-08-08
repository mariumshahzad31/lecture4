word_meanings = {
    "table": ["a piece of furniture", "list of facts & figures"],
    "cat": "a small animal"
}

print(word_meanings["table"])   
print(word_meanings["cat"])     

marks = {}   

for i in range(3):
    subject = input("Enter subject name: ")
    mark = float(input(f"Enter marks for {subject}: "))
    marks[subject] = mark

print(marks)

contacts = {
    "Ali": "0300-1234567",
    "Sara": "0311-9876543",
    "Zain": "0345-5551234"
}

name = input("Search contact name: ")
number = contacts.get(name, "Contact not found")
print(number)

text = "the quick brown fox jumps over the lazy dog the fox runs"
words = text.split()

freq = {}
for word in words:
    freq[word] = freq.get(word, 0) + 1

print(freq)
