# 1. Positive, Negative, or Zero
n = int(input("Enter a number:"))
if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")
# 2. Even or Odd
n = int(input("Enter a number: "))
if n % 2 == 0:
    print("Even")
else:
    print("Odd")
# 3. Eligible to Vote
age = int(input("Enter age: "))
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible")
# 4. Greater of Two Numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a > b:
    print(a)
else:
    print(b)
# 5. Divisible by 5
n = int(input("Enter number: "))
if n % 5 == 0:
    print("Divisible by 5")
else:
    print("Not divisible by 5")
# 6. Multiple of 3
n = int(input("Enter number: "))
if n % 3 == 0:
    print("Multiple of 3")
else:
    print("Not multiple of 3")
# 7. Vowel or Consonant
ch = input("Enter a character: ")
if ch in "aeiouAEIOU":
    print("Vowel")
else:
    print("Consonant")
# 8. Greater than 100
n = int(input("Enter number: "))
if n > 100:
    print("Greater than 100")
else:
    print("Not greater than 100")
# 9. Leap Year
year = int(input("Enter year: "))
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not Leap Year")
# 10. Temperature
temp = float(input("Enter temperature: "))
if temp > 30:
    print("Hot")
else:
    print("Cold")
# 11. Grade
marks = int(input("Enter marks: "))
if marks >= 90:
    print("A")
elif marks >= 75:
    print("B")
elif marks >= 50:
    print("C")
else:
    print("Fail")
# 12. Simple Calculator
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operator (+,-,*,/): ")

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    if b != 0:
        print(a / b)
    else:
        print("Division by zero not allowed")
else:
    print("Invalid operator")
# 13. FizzBuzz
n = int(input("Enter number: "))
if n % 3 == 0 and n % 5 == 0:
    print("FizzBuzz")
elif n % 3 == 0:
    print("Fizz")
elif n % 5 == 0:
    print("Buzz")
else:
    print(n)
# 14. Character Type
ch = input("Enter character: ")

if 'A' <= ch <= 'Z':
    print("Uppercase")
elif 'a' <= ch <= 'z':
    print("Lowercase")
elif '0' <= ch <= '9':
    print("Digit")
else:
    print("Special Character")
# 15. Tax Percentage
salary = float(input("Enter salary: "))

if salary < 250000:
    print("No Tax")
elif salary <= 500000:
    print("5% Tax")
elif salary <= 1000000:
    print("20% Tax")
else:
    print("30% Tax")
# 16. Largest of Three Numbers
a = int(input())
b = int(input())
c = int(input())

if a > b:
    if a > c:
        print(a)
    else:
        print(c)
else:
    if b > c:
        print(b)
    else:
        print(c)
# 17. Login System
user = input("Username: ")
pwd = input("Password: ")

if user == "admin" and pwd == "1234":
    print("Login Successful")
else:
    print("Login Failed")
# 18. Positive then Even/Odd
n = int(input("Enter number: "))

if n > 0:
    if n % 2 == 0:
        print("Positive Even")
    else:
        print("Positive Odd")
else:
    print("Not Positive")
# 19. ATM Withdrawal
balance = float(input("Balance: "))
amount = float(input("Withdraw amount: "))

if amount <= balance:
    if amount <= 10000:
        print("Transaction Successful")
    else:
        print("Withdrawal limit exceeded")
else:
    print("Insufficient Balance")
# 20. Student Result
marks = int(input("Enter marks: "))

if marks >= 35:
    print("Pass")
    if marks >= 75:
        print("Distinction")
    elif marks >= 60:
        print("First Class")
else:
    print("Fail")
# 21. Three-Digit Number
n = int(input("Enter number: "))
if 100 <= abs(n) <= 999:
    print("3-digit number")
else:
    print("Not a 3-digit number")
# 22. Valid Triangle
a = int(input())
b = int(input())
c = int(input())

if a + b + c == 180:
    print("Valid Triangle")
else:
    print("Invalid Triangle")
# 23. Second Largest of Three Numbers
a = int(input())
b = int(input())
c = int(input())

if (a > b and a < c) or (a < b and a > c):
    print(a)
elif (b > a and b < c) or (b < a and b > c):
    print(b)
else:
    print(c)
# 24. Alphabet Check
ch = input("Enter character: ")

if ('A' <= ch <= 'Z') or ('a' <= ch <= 'z'):
    print("Alphabet")
else:
    print("Not Alphabet")
# 25. Electricity Bill
units = int(input("Enter units: "))

if units <= 100:
    bill = 0
elif units <= 200:
    bill = (units - 100) * 5
else:
    bill = 100 * 5 + (units - 200) * 10

print("Bill =", bill)
# 26. Movie Ticket Pricing
age = int(input("Enter age: "))

if age < 12:
    print("Child Ticket")
elif age > 60:
    print("Senior Ticket")
else:
    print("Adult Ticket")
# 27. Login with Maximum 3 Attempts
for i in range(3):
    user = input("Username: ")
    pwd = input("Password: ")

    if user == "admin" and pwd == "1234":
        print("Login Successful")
        break
    else:
        print("Wrong Credentials")
else:
    print("Account Locked")

# 28. Palindrome Number
n = input("Enter number: ")
if n == n[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
# 29. Shopping Discount
amount = float(input("Enter amount: "))
if amount >= 5000:
    discount = amount * 0.20
elif amount > 2000:
    discount = amount * 0.10
else:
    discount = 0
print("Discount =", discount)
print("Final Amount =", amount - discount)

# 30. Traffic Signal
signal = input("Enter signal (Red/Yellow/Green): ")
if signal.lower() == "red":
    print("Stop")
elif signal.lower() == "yellow":
    print("Wait")
elif signal.lower() == "green":
    print("Go")
else:
    print("Invalid Signal")