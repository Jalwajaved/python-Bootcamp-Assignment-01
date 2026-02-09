#Part A: Variables & Data Types
#Q1. Store your name and print
name="jalwa javed"
print(name)

#Q2.Create age and height variables
age = 21
height = 5.7

print(age)
print(height)

#Q3. Print data type of a number
num = 10
print(type(num))

#Q4. Boolean variable
is_student = True
print(is_student)

#Q5. Take number from user
number = int(input("Enter a number: "))
print(number)

#Part B: Operators & Conditional Statements
#Q6. Sum of two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Sum =", a + b)

#Q7. Check greater number
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

if x > y:
    print("First number is greater")
else:
    print("Second number is greater")
    
#Q8. Even or odd number
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")

#Q9. Pass or Fail
marks = int(input("Enter your marks: "))

if marks >= 50:
    print("Pass")
else:
    print("Fail")

#Q10. Compare with 10
n = int(input("Enter a number: "))

if n < 10:
    print("Less than 10")
elif n == 10:
    print("Equal to 10")
else:
    print("Greater than 10")

#Mini Project: Positive or Negative Number
number = int(input("Enter a number: "))

if number >= 0:
    print("Positive number")
else:
    print("Negative number")


