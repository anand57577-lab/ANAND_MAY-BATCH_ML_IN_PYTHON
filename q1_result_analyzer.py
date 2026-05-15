#inputs 

name = input("Enter your name : ")
roll = int(input("Enter your roll no : "))
marks = []
for i in range(5):
    mark = float(input("marks = "))
    marks.append(mark)
   
print("name = ",name)
print("roll = ",roll)
print("marks = " , marks)

#solution and outputs

print(f"Student:{name}(Roll: {roll})")
total = sum(marks)
avgerage = total/5
print(f"Total:{total},Average:{avgerage}")
if avgerage >= 90:
    print("Grade A")
elif avgerage >= 75:
    print("Grade B")
elif avgerage >= 60:
    print("Grade C")
elif avgerage>=40:
    print("Grade D")
else:
    print("Fail")

lowmarks = []

for i in range(len(marks)):
    if marks[i]<40:
        lowmarks.append(f"subject{i+1}")
if lowmarks:   
    print("Subjects below 40:"," ".join(lowmarks))
else:
    print("Subjects below 40: None")


