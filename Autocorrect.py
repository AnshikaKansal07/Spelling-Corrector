from textblob import TextBlob as T
num = int(input("How many words to correct? "))
l = []
for i in range(num):
    word = input("Enter incorrect word: ")
    l.append(word)
correct_ans = []
for i in l:
    correct_ans.append(T(i).correct())
print("Wrong words :", l)
for i in correct_ans:
    print("Corrected Word is :", i)