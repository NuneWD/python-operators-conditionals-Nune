# DAY 1 – Logic, Binary, Lambda & Operator Precedence

# TASK 1 – LOGIC OPERATORS
# Create three boolean variables.
# Use AND, OR, NOT to print different results.
a = True
b = False
c = True

print("a and b ->", a and b)      
print("a or b  ->", a or b)
print("not b   ->", not b)  
print("(a and c) or b ->", (a and c) or b)

# TASK 2 – LOGIC PRACTICE
# Given: is_member = True, has_coupon = False
# Print whether discount applies using logic operators.
is_member = True
has_coupon = False

discount_applies = is_member or has_coupon
print("Discount applies:", discount_applies)

# TASK 3 – BINARY OPERATORS
# Print results for:  5 & 3 ;  5 | 3 ;  5 ^ 3 ;  5 << 1 ;  5 >> 1
print("5 & 3 =", 5 & 3)   
print("5 | 3 =", 5 | 3)   
print("5 ^ 3 =", 5 ^ 3)   
print("5 << 1 =", 5 << 1) 
print("5 >> 1 =", 5 >> 1) 

# TASK 4 – BINARY CONVERSIONS
# Convert a number to binary using bin().
# Convert binary back using int(binary, 2).
n = 13
binary = bin(n)              
print("bin:", binary)

back = int(binary, 2)      
print("int:", back)

# TASK 5 – LAMBDA OPERATORS
# Create lambda functions for: - square of a number ; - sum of two numbers ; - check if a number is even
square = lambda x: x * x
add = lambda x, y: x + y
is_even = lambda x: x % 2 == 0

print("square(5) =", square(5))
print("add(3,4) =", add(3,4))
print("is_even(6) =", is_even(6))

# TASK 6 – LAMBDA SORTING
# Sort: [("Alice", 25), ("Bob", 19), ("Eve", 30)] by age using lambda.
people = [("Alice", 25), ("Bob", 19), ("Eve", 30)]
sorted_by_age = sorted(people, key=lambda t: t[1])
print(sorted_by_age)

# TASK 7 – OPERATOR PRECEDENCE
# Calculate: 5 + 3 * 2 ** 2 / 2 - Show steps.
step1 = 2 ** 2
step2 = 3 * step1
step3 = step2 / 2
result = 5 + step3

print("Steps:", step1, step2, step3, result)

# TASK 8 – OPERATORS 1
# Create two numbers and print: + - * / // % **
x = 9
y = 4

print("x + y =", x + y)
print("x - y =", x - y)
print("x * y =", x * y)
print("x / y =", x / y)    
print("x // y =", x // y)   
print("x % y =", x % y)    
print("x ** y =", x ** y)  

# TASK 9 – OPERATORS 2
# Calculate BMI using: weight / height**2
weight = 70  # kg
height = 1.75  # m

bmi = weight / height**2
print("BMI =", bmi)

# TASK 10 – OPERATORS 3
# Increase number by 10, multiply by 3, subtract 5.
n = 8
n = n + 10
print("after +10:", n)
n = n * 3
print("after *3 :", n)
n = n - 5
print("after -5 :", n)


# TASK 11 – OPERATORS 4
# Swap values using arithmetic only.
a = 5
b = 12

a = a + b  
b = a - b  
a = a - b  

print("a =", a, "b =", b)  


# DAY 2 – Operators, Casting, Rounding, Conditionals

# TASK 12 – OPERATORS 5
# Given x = 15, y = 4 print: x // y ; x % y ; (x + y) * (x - y)
x = 15
y = 4

print("x // y =", x // y)          
print("x % y =", x % y)            
print("(x + y) * (x - y) =", (x + y) * (x - y))

# TASK 13 – OPERATORS 6
# Create three variables, compute average.
a, b, c = 10, 15, 20
avg = (a + b + c) / 3
print("Average =", avg)

# TASK 14 – OPERATORS 7
# Simulate checkout: price_a = 4.99 ; price_b = 7.49 ; tax = 0.12 - Compute total.
price_a = 4.99
price_b = 7.49
tax = 0.12 

subtotal = price_a + price_b
total = subtotal * (1 + tax)
print("Subtotal =", subtotal)
print("Total with tax =", total)

# TASK 15 – OPERATORS 8
# Compute compound interest: A = P * (1 + r)**t
P = 1000   # capitale
r = 0.05   # tasso annuo 5%
t = 3      # anni

A = P * (1 + r)**t
print("Amount after", t, "years =", A)

# TASK 16 – CASTING
# Convert: "123" ® int ; "45.9" ® float ; 100 ® string
a = int("123")
b = float("45.9")
c = str(100)

print(type(a), a)
print(type(b), b)
print(type(c), c)

# TASK 17 – CASTING PRACTICE
# Ask user for age as string ® convert to int ® add 5.
age_str = input(38)
age = int(38)
print("Tra 5 anni avrai:", age + 5)

# TASK 18 – ROUNDING
# Round 4.456 to: nearest integer ; 1 decimal ; 2 decimals
n = 4.456
print("nearest int:", round(n))
print("1 decimal:", round(n, 1))
print("2 decimals:", round(n, 2))

# TASK 19 – ROUNDING PRACTICE
# Round list [4.67, 5.12, 3.49] to 1 decimal.
nums = [4.67, 5.12, 3.49]
rounded = [round(x, 1) for x in nums]
print(rounded) 

# TASK 20 – CONDITIONAL STATEMENTS BASIC
# Given score = 78 print pass/fail.
score = 78
if score >= 60:
    print("Pass")
else:
    print("Fail")


# TASK 21 – CONDITIONAL CHAINS
# Temperature: <0 freezing ; 0–15 cold ; 16–25 warm ; >25 hot
temp = 18

if temp < 0:
    print("freezing")
elif 0 <= temp <= 15:
    print("cold")
elif 16 <= temp <= 25:
    print("warm")
else:
    print("hot")

# TASK 22 – CONDITIONAL & OPERATORS
# Given age and has_id determine club entry.
age = 19
has_id = True

if age >= 18 and has_id:
    print("Entry allowed")
else:
    print("Entry denied")


# TASK 23 – NESTED CONDITIONALS
# Income + credit score ® check loan eligibility.
income = 35000
credit_score = 680

if income >= 30000:
    if credit_score >= 700:
        print("Loan approved at best rate")
    elif credit_score >= 650:
        print("Loan approved at standard rate")
    else:
        print("Loan requires co-signer")
else:
    print("Income too low for loan")


# TASK 24 – MINI PROJECT – CONDITIONALS
# Username + password check logic.
username_input = input("Nune")
password_input = input("123")

stored_user = "student"
stored_pass = "python123"

if username_input == stored_user and password_input == stored_pass:
    print("Login successful")
elif username_input == stored_user:
    print("Wrong password")
else:
    print("Unknown username")



# BIG PRACTICAL SECTION


# TASK 25 – COMBINED OPERATORS
# Input two numbers ® print all operator results + even/odd checks.
a = 8
b = 3

print("a + b =", a + b)
print("a - b =", a - b)
print("a * b =", a * b)
print("a / b =", a / b)
print("a // b =", a // b)
print("a % b =", a % b)
print("a ** b =", a ** b)

print("a is", "even" if a % 2 == 0 else "odd")
print("b is", "even" if b % 2 == 0 else "odd")



# TASK 26 – BINARY + LAMBDA
# List: [3, 5, 12, 7]
# Lambda to double each.
# Print binary of each.
nums = [3, 5, 12, 7]

double = list(map(lambda x: x * 2, nums))

binaries = [bin(x) for x in double]

print("doubled:", double)
print("binaries:", binaries)


# TASK 27 – STRING + LOGIC + CASTING
# Input year of birth ® compute age ® classify minor/adult.
from datetime import date
birth_year = int(input("1986"))
current_year = date.today().year
age = current_year - birth_year

status = "adult" if age >= 18 else "minor"
print("Hai", age, "anni - sei", status)


# TASK 28 – OPERATOR PRECEDENCE
# Compute: (10 + 3 * 5)**2 / (4 % 3 + 1)
num = (10 + 3 * 5)**2 / (4 % 3 + 1)
print(num)  


# TASK 29 – CONDITIONAL CALCULATOR
# Ask: number1 ; number2 ; operator (+, -, *, /) ; Return result.
n1 = float(input("number1: "))
n2 = float(input("number2: "))
op = input("operator (+ - * /): ")

if op == "+":
    res = n1 + n2
elif op == "-":
    res = n1 - n2
elif op == "*":
    res = n1 * n2
elif op == "/":
    if n2 == 0:
        res = "Error: division by zero"
    else:
        res = n1 / n2
else:
    res = "Unknown operator"

print("Result:", res)


# TASK 30 – MINI PROGRAM
# Use variables, operators, logic, rounding, lambda, conditionals.
# Print formatted summary.
# dati di esempio
price = 49.99
quantity = 3
tax = 0.22 
discount_lambda = lambda q: 0.1 if q >= 3 else 0.0 

subtotal = price * quantity
discount_rate = discount_lambda(quantity)
discount_amount = subtotal * discount_rate
total = (subtotal - discount_amount) * (1 + tax)

subtotal = round(subtotal, 2)
discount_amount = round(discount_amount, 2)
total = round(total, 2)

print(f"Subtotal: €{subtotal}")
print(f"Discount ({discount_rate*100}%): -€{discount_amount}")
print(f"Tax: {tax*100}%")
print(f"Total: €{total}")


