#what is function
#A function is block of code that runs only when it is called .

# why use function
#1. avoid repeating code
#2.makes program clean & organized
#3. easy to debug and reuse

# syntax
#def function_name():
#code

#ex:
def greet():
    print("hello world")
greet()

# function with parameters
#used to pass value

def greet(name):
    print(f"hello {name}")
greet("janvi")
greet("shreyarth")
greet("AICW")
 
#step:2
def greet(name="student"):
    print(f"hello {name}")
greet()
greet("shreyarth")
greet("AICW")


#function with return value
#used when we want to send result back
def add(a,b):
   return a+b
result = add(2,3)
print(result)

#task 1: craete a function to  make calculate and return result
def calculate(a, b):
    sum_result = a + b
    return sum_result

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

result = calculate(num1, num2)
print("Result is:", result) 

#task 2:create a function to check if a number is even or odd
num = int(input("enter a number"))
def check_even_odd(num):
 if num % 2 == 0:
    return "even"
 else:
    return "odd"

#check_even_odd(4)
#check_even_odd(7)
#check_even_odd(num)
result = check_even_odd(num)
print(result)

#task 3 create a function to find the faactorial of a number
#hint use a loop or recursion
def fact(num):
    if num == 0 or num == 1:
        return 1
    else:
        return num * fact(num - 1)

n = int(input("Enter a number: "))
result = fact(n)  
print("Factorial is:", result)

#tesk 4:
#create a function to find maximum of three number
def find_max(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

a = float(input("Enter number 1: "))
b = float(input("Enter number 2: "))
c = float(input("Enter number 3: "))

result = find_max(a, b, c)
print("Maximum value is:", result)

#task 5 create a function to check if s string is palindrome
#input_str = "madam"
def is_palindrome(s):
   s = s.replace(""," ").lower()
   return s == s[::-1]

input_str = input("enter  a string:")
result = is_palindrome(input_str)
if result:
   print(f"{input_str} is palindrome")
else:
   print(f"{input_str} is not palindromes")

#task 6 create a function to calculte the area of a circle
#hint: Area = 3.14 * r^2
#radius = 5
#area = 3.14 *radius ** 2


def area_of_circle(radius):
    return 3.14 * radius ** 2

radius = float(input("Enter radius: "))
area = area_of_circle(radius)
print("Area of circle is:", area)