print("These are the marks of 5 students: ")
marks=[27,50,45,38,40]
a=0
print(marks)
for i in marks:
    a=a+i
print("Sum of marks=",a)
print("Average marks=",a/len(marks))
print("Lowest marks=",min(marks))
print("Highest marks=",max(marks))
