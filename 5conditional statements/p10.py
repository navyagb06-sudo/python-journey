print("enter the student marks")
marks=int(input())
print("enter the family income")
income=int(input())
if(marks>=95 and income<=10000):
    print("full eligible")
elif(marks>=85 and income<=20000):
    print("partial")
else:
    print("not eligible")
