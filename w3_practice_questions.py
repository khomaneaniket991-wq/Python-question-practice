# print("Hello,Emil!")
# print("Welcome to the party!")

# print("Celsius to Fahrenheit")
# cel = float(input("Enter value in celsius"))
# fhr1 = cel * 1.8
# fhr2 = fhr1 + 32
# print("Answer in Fahrenheit =", fhr2)

# print("Even or odd")
# num = int(input("Enter a number :"))
# if num%2 == 0 :
#     print("Number is even")
# else :
#     print("Number is odd")

# print("Make a username")
# name1 = input("Enter your first name :")
# name2 = input("Enter your second name :")
# username = name1.lower() + "." + name2.lower() + "47"
# print("Username :", username)]

# print("Voting age")
# age = float(input("enter your age :"))
# if (age >=18):
#     print("can vote")
# else:
#     print("can't vote")

# print("Grade calculator")
# marks = float(input("Enter your marks :"))
# if (marks >= 90):
#     print("your grade is A")
# elif (marks >= 80 and marks < 90):
#     print("your grade is b")
# elif (marks >= 70 and marks < 80):
#     print("grade is c")
# elif ( marks >= 60 and marks < 70):
#     print("grade is d")
# else:
#     print("your grade is F")

# print("MULTIPLICATION TABLE FOR A GIVEN NUMBER")
# def multi_table(a):
#     for n in range(1,10,1):
#         print(a*n)
#     return
# a = int(input("Enter a digit :"))
# print(multi_table(a))

# print("FACTORIAL OF A NUMBER ")
# def fact_num(a):
#     result = 1
#     i = 1
#     while i<=a:
#         result *= i
#         i += 1
#     print(result)
#     return
# num = int(input("Enter your number :"))
# print(fact_num(num))

# print("SUM OF NUMBERS")
# def sum_num(a):
#     for i in range(0,a,1):
#         b += i
#         print(b)
#         return
# num = int(input("Enter your number :"))
# print("sum of numbers is :",sum_num(num))

# print("AREA CALCULATOR")
# def rect_area(a,b):
#     area = a*b
#     print(area)
#     return
# def tri_area(h,b):
#     area = 0.5*h*b
#     print(area)
#     return
# def cir_area(r):
#     area = 2*3.14*r
#     print(area)
#     return
# l = float(input("Enter length:"))
# b = float(input("Enter breadth:"))
# print(rect_area(l,b))
# h = float(input("Enter height:"))
# b = float(input("Enter breadth:"))
# print(tri_area(h,b))
# r = float(input("Enter radius :"))
# print(cir_area(r))

# print("shopping receipt")
# n = int(input("Enter number of items :"))
# list = []
# for i in range(n):
#     name = input(f"Enter item {i+1} name :")
#     qty = int(input(f"Enter item {i+1} quantity :"))
#     price = float(input(f"Enter item {i+1} price :"))
#     total = qty*price
#     list.append((name, qty, price, total))
# print("----SHOPPING RECEIPT----")
# grandtotal = 0
# for name,qty,price,total in list:
#     print(f"{name}*{qty} @ {price:.2f} = {total:.2f}")
#     grandtotal += total
#     print(f"TOTAL : {grandtotal:.2f}")
#     print("Thanks for shopping\nCome back again next time")

# print("personal details")
# n = int(input("Enter number of details :"))
# details = {}
# for i in range (n):
#     feild = input(f"Enter {i+1} feild name :")
#     value = input(f"Enter value of {feild}")
#     details[feild] = value
# print("\n-----PERSONAL DETAILS-----\n")
# for feild,value in details.items():
#     print(f"{feild:<15}: {value}")
# print("swap values")
# a = input("Enter first value :")
# b = input("Enter second value :")
# a,b = b,a
# print("First value :",a)
# print("Second value :",b)

# print("RECTANGLE BORDER MADE UP OF STARS")
# a = input("Enter symbol :")
# b = int(input("Enter no. of rows used in pattern :"))
# c = int(input("Enter no. of coloumns used in pattern :"))
# for i in range(b):
#     for j in range(c):
#         if (i == 0 or i == b-1 or j == 0 or j == c-1):
#             print(a,end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# print("READ A MESSAGE AND A NUMBER AND READ IT THAT MANY TIMES")
# A = input("Enter the message :")
# B = int(input("Enter the number of times this message should repeat :"))
# for i in range(B):
#     print(A)
# print("CURRENCY EXCHANGE FRROM AN AMOUNT AND RATE")
# a = int(input("Enter the amount in dollars :"))
# b = a*90
# print("Your amount in rupees is :", b)

# print("BMI CALCULATOR")
# mass = float(input("Enter your body weight in KG :"))
# height = float(input("Enter your body height in meters :"))
# H2 = height*height
# BMI = mass/H2
# print("Your BMI is :", BMI)

# print("=== Simple Calculator ===")

# # Take two inputs
# a = float(input("Enter first number: "))
# b = float(input("Enter second number: "))

# # Show menu
# print("\nSelect operation:\n")
# print("1. Addition")
# print("2. Subtraction")
# print("3. Multiplication")
# print("4. Division")
# choice = input("Enter choice (1/2/3/4): ")
# if choice == "1":
#     print("Result:", a + b)
# elif choice == "2":
#     print("Result:", a - b)
# elif choice == "3":
#     print("Result:", a * b)
# elif choice == "4":
#     if b != 0:
#         print("Result:", a / b)
#     else:
#         print("Error: Cannot divide by zero")
# else:
#     print("Invalid choice")


# print("===DISCOUNT CALCULATOR===")
# price = float(input("Enter the original price :"))
# discount  = float(input("Enter the discount :"))
# discounted_price = (discount/100)*price
# original_price = price + discounted_price
# print(f"/nOriginal price :{price:<10.2f}")
# print(f"/nOriginal discount :{discounted_price:<10.2f}")
# print(f"/nOriginal price :{original_price:<10.2f}")

# print("SPLIT THE BILL")
# bill = float(input("Enter total bill :"))
# num = int(input("Enter total number of people :"))
# split = bill/num
# print(f"/nSplit is - {split:.2f}")


# print("DIGIT EXTRACTOR")
# n1 = input("Enter a 3 digit number :")
# digits = list(n1)
# print("first digit",digits[0])
# print(["second digit",digits[1]])
# print("third digit",digits[2])

# print("WORD COUNTER")
# sen = input("Enter the sentence :")
# sen = sen.split()
# count = len(sen)
# print("NO.OF WORDS ARE  :",count)

# text = input("Enter a string: ")
# num = int(input("Enter a number: "))
# for i in range(num):
#     print(text)

# num = int(input("Enter a number :"))
# range_ = int(input("Enter the range :"))
# if num in range(range_):
#     print("It is in given range")
# else:
#     print("It is not in range")

# password = input("Enter your password: ")

# if len(password) >= 8:
#     print("Password is long enough.")
# else:
#     print("Password is too short.")

# word = input("Enter a word: ")
# print("First character:", word[0])
# print("Last character:", word[-1])

# upper_text = text.upper()
# length = len(upper_text)
# print("Uppercase string:", upper_text)
# print("Length of string:", length)

# print("TICKET TYPE AND PRICE")
# age = int(input("Enter your age: "))
# if age <= 5:
#     ticket_type = "Infant"
#     price = 0
# elif age <= 13 and age>5:
#     ticket_type = "Child"
#     price = 50
# elif age <=18 and age>13:
#     ticket_type = "Teen"
#     price = 100
# elif age <=60 and age>18:
#     ticket_type = "Adult"
#     price = 200
# else:
#     ticket_type = "Senior"
#     price = 120
# print("Ticket Type:", ticket_type)
# print("Price:", price)

# print("NEGATIVE,POSITIVE OR ZERO")
# num = int(input("Enter a number: "))

# if num > 0:
#     print("The number is positive.")
# elif num < 0:
#     print("The number is negative.")
# else:
#     print("The number is zero.")

# print("SMALLEST OF THREE NUMBERS")
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# if a < b:
#     if a < c:
#         smallest = a
#     else:
#         smallest = c
# else:
#     if b < c:
#         smallest = b
#     else:
#         smallest = c

# print("The smallest number is:", smallest)

# print("COUTNDOWN")
# num = int(input("Enter a number :"))
# for i in range(num):
#     if (num !=0 ):
#         print(num)
#         num -= 1
    
# print("FISSBUSS")
# for i in range(1, 101):
#     if i % 3 == 0 and i % 5 == 0:
#         print("FizzBuzz")
#     elif i % 3 == 0:
#         print("Fizz")
#     elif i % 5 == 0:
#         print("Buzz")
#     else:
#         print(i)


# n = int(input("Enter N: "))
# SUM = n+1
# pro = n*SUM
# div = pro/2
# # print("Sum =", div)

# print("RIGHT ANGLED TRIANGLE OF STARS")
# rows = 5
# for i in range(1, rows + 1):
#     print("*" * i)

# print("Tip calculator")
# def tip_calculator(bill_amount, tip_percent):
#     tip = (bill_amount * tip_percent) / 100
#     total = bill_amount + tip

#     print(f"Bill Amount: ₹{bill_amount}")
#     print(f"Tip ({tip_percent}%): ₹{tip:.2f}")
#     print(f"Total Amount: ₹{total:.2f}")
#     return
# tip_calculator(2000,3)

# print("POWER FUNCTION")
# def power(base, exponent):
#     return base ** exponent
# num = int(input("Enter base: "))
# exp = int(input("Enter exponent: "))
# print("Result:", power(num, exp))

# print("AVERAGE CALCULATOR")
# def calculate_average(scores):
#     total = sum(scores)
#     count = len(scores)
#     average = total / count
#     return average
# AVG = calculate_average([23, 45, 56, 12, 35])
# print("average:",AVG)

# print("COUNT MATCHES")
# numbers = [1, 2, 3, 2, 4, 2, 5]
# target = 2
# result = numbers.count(target)
# print("Count:", result)

# def find_smallest_largest(numbers):
#     smallest = numbers[0]
#     largest = numbers[0]
#     for num in numbers:
#         if num < smallest:
#             smallest = num
#         if num > largest:
#             largest = num
#     return smallest, largest
# smallest, largest = find_smallest_largest([23, 45, 56, 12, 35])
# print("Smallest:", smallest)
# print("Largest:", largest)

# print("ABSOLUTE DIFFERENCE")
# def absolute_difference(a,b):
#     diff = a-b
#     if diff<0 :
#         diff = -diff
#     else:
#         diff = diff
#     print(diff)
#     return diff
# a = int(input("Enter first number :"))
# b = int(input("Enter second number :"))
# num = absolute_difference(a,b)
# print("Absolute Difference is :", num)

# print (" Leap year")
# year = int(input("Enter a year :"))
# if(year%400 == 0) or (year%4 == 0 and year%100 != 0):
#     print(f"{year} is a leap year")
# else:
#     print(f"{year} is not a leap year")

# print("Day of week")
# days = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday",  "sunday"]
# day = int(input("Enter a day from 1-7"))
# if 1 <= day <= 7:
#     print(days[day - 1])
# else:
#     print("Invalid day number")

# print("TYPE OF TRIANGLE")
# a = int(input("Enter first side: "))
# b = int(input("Enter second side: "))
# c = int(input("Enter third side: "))

# if a == b == c:
#     print("Equilateral Triangle")
# elif a == b or b == c or a == c:
#     print("Isosceles Triangle")
# else:
#     print("Scalene Triangle")

# print("Reverse words")
# sen = input("Enter a sentence :")
# words = sen.split()
# sen_rev = words[::-1]
# print(" ".join(sen_rev))

# print("TIME CONVERTER")
# seconds = int(input("Enter total seconds: "))
# hours = seconds // 3600
# minutes = (seconds % 3600) // 60
# remaining_seconds = seconds % 60
# print("Hours:", hours)
# print("Minutes:", minutes)
# print("Seconds:", remaining_seconds)

# #print("reversed words")
# word = input("Enter a sentence :")
# words = word.split()
# Reversed_words = words[::-1]

# print("Reversed sentence:", " ".join(Reversed_words))

# #print("Palindrome check")
# word = input("Enter a word :")
# if(word == word[::-1]):
#     print(f"{word} is palindrome")
# else:
#     print(f"{word} is not a palindrome")

# print("count vowels")
# text = input("Enter a string :")
# count = 0
# for ch in text:
#     if ch in "aeiouAEIOU":
#         count += 1
# print("No. of vowels :", count)

# # TITLE CASE
# sentence = input("Enter a sentence :")
# words = sentence.split()
# result = ""
# for word in words:
#     result += word[0].upper() + word[1:] + " "
# print(result.strip())

# prime factors
# n = int(input("Enter a number : "))
# for i in range(2,n+1):
#     if n%i == 0:
#         is_prime = True
#         for j in range(2,i):
#             if i%j == 0:
#                 is_prime = False
#             break
#         if is_prime:
#             print(i)

# # power of two
# found = False
# n = int(input("Enter a number : "))
# for i in range(1,n+1):
#     for j in range(1,i):
#         if i**j == n :
#             print(f"{i} and {j} are the 2 numbers")
#             found = True
# if not found :
#     print("There are no pair")
        
# Sum of squares
# n = int(input("Enter a number : "))
# sq = 0
# for i in range(1,n+1):
#     sq += i**2
# print(sq)

# LCM CALCULATOR
