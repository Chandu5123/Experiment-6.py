1 #Function to Find Sum of Squares
def sumSquares(numbers):
    total=0
    for num in numbers:
        total=total+(num*num)
    return total
list1=[2,3,4,5]
print("Sum of Squares =",sumSquares(list1))

2 #Function with Default Arguments
def student(name,course="MCA"):
    print("Name :",name)
    print("Course :",course)
student("Rahul")
student("Keerthi","MBA")

3 #Recursive Factorial
def factorial(n):
    if n==1:
       return 1
    else:
      return n*factorial(n-1)
num=int(input("Enter Number : "))
print(factorial(num))

4 #Lambda Function
square=lambda x:x*x
print(square(8))

5 #Sum using Lambda
addition=lambda a,b:a+b
print(addition(25,40))

6 #Exception Handling
try:
    a=int(input("Enter First Number : "))
    b=int(input("Enter Second Number : "))
    print("Division =",a/b)
except ZeroDivisionError:
    print("Division by Zero Not Possible")
except ValueError:
    print("Enter Integer Values Only")

7 #Multiple Exceptions
try:
    numbers=[10,20,30]
    print(numbers[5])
except IndexError:
    print("Invalid Index")
except Exception as e:
    print(e)

8 #finally Block
try:
    file=open("sample.txt","r")
except FileNotFoundError:
    print("File Not Found")
finally:
    print("Program Completed")

9 #Writing into File
file=open("students.txt","w")
file.write("Rahul\n")
file.write("Keerthi\n")
file.write("Ravi\n")
file.close()
print("Data Stored Successfully")

10 #Reading File
file=open("students.txt","r")
print(file.read())
file.close()

11 #Append Data
file=open("students.txt","a")
file.write("\nAnil")
file.close()
print("Data Added")

12 #Count Number of Lines
file=open("students.txt","r")
count=0
for line in file:
    count=count+1
print("Lines =",count)
file.close()

13 #Search Word in File
word=input("Enter Word : ")
file=open("students.txt","r")
content=file.read()
if word in content:
    print("Found")
else:
    print("Not Found")
file.close()

14 #Copy File
source=open("students.txt","r")
destination=open("backup.txt","w")
destination.write(source.read())
source.close()
destination.close()
print("Backup Created")

15 #Student Marks using Functions
def calculate(mark1,mark2,mark3):
    total=mark1+mark2+mark3
    average=total/3
    return total,average
t,a=calculate(80,75,90)
print("Total =",t)
print("Average =",a)
