### question 1
number=int(input("Enter a number: "))
if number>0:
    print("The number is positive")
elif number<0:
    print("The number is negative")
else:
    print("The number is zero")
# questiion 2
value=input("Enter a value: ")
if value in "aeiouAEIOU":
    print("The value is a vowel")   
else:
    print("The value is a consonant")
#questuin 3
number=int(input("Enter a number: "))
if number in range(1, 101):
    print("The number is between 1 and 100")
else:
    print("The number is not between 1 and 100")

#question 4

number=int(input("Enter a number: "))
if number%2==0:
    print(number,"The number is even")
else:
    print(number,"The number is odd")

#question 5
grade=int(input("Enter your grade: "))
if grade <0 or grade > 100:
    print("Invalid grade")
elif grade>=90:
    print("A+")
elif grade>=80:
    print("A")
elif grade>=70:
    print("B+")
elif grade>=60:
    print("B")
elif grade>=50:
    print("C")
elif grade>=40:
    print("D")
else:
    print("Fail")
#questiiion 6
print("Calculator")
print("1. Addition+")
print("2. Subtraction-")
print("3. Multiplication*")
print("4. Division/")
operation=input("Enter the operation you want to perform: ")
if operation=="+":
    num1=int(input("Enter first number: "))
    num2=int(input("Enter second number: "))
    print("The sum is:",num1+num2)
elif operation=="-":
    num1=int(input("Enter first number: "))
    num2=int(input("Enter second number: "))
    print("The difference is:",num1-num2)
elif operation=="*":
    num1=int(input("Enter first number: "))
    num2=int(input("Enter second number: "))
    print("The product is:",num1*num2)
else:
    num1=int(input("Enter first number: "))
    num2=int(input("Enter second number: "))
    print("The quotient is:",num1/num2)

#question 7
number=int(input("Enter a number: "))
if number/7==0:
    print("The number is divisible by 7")
else:
    print("The number is not divisible by 7")

#question 8
lift=int(input("Enter the lift number: "))
if lift==1:
    print("You are on the first floor")
elif lift==2:
    print("You are on the second floor")
elif lift==3:
    print("You are on the third floor")
elif lift==4:
    print("You are on the fourth floor")
else:
    print("You are on the fifth floor")

##question 9
trafficlight=input("Enter the traffic light color: ")
if trafficlight=='red':
    print("Stop")
elif trafficlight=='yellow':
    print("Get ready to stop")
elif trafficlight=='green':
    print("Go")
else:
    print("Invalid traffic light color")
## questiion 10
bank_loan=int(input('Enter bannk loan amount:'))
monthly_income=int(input('Enter monthly income:'))
credit_score=int(input('Enter credit score:'))
if age>=21 and age<=60:
    print("You are eligible for bank loan")
elif monthly_income>=30000:
    print("You are eligible for bank loan")
elif credit_score>=700:
    print("You are eligible for bank loan")
else:
    print("You are not eligible for bank loan") 
## question 11
# Ask the user for their salary and years of service
salary = float(input("Enter your salary: "))
years_of_service = float(input("Enter your years of service: "))

# Check if years of service is more than 5 years
if years_of_service > 5:
    bonus = salary * 0.05
    print(f"Congratulations! Your net bonus amount is: {bonus}")
else:
    print("Sorry, you are not eligible for a bonus. Your net bonus amount is: 0")


#12
age=int(input("Enter your age: "))
gender=input("Enter your gender: ")
number_of_days=int(input("Enter number of days: "))
if age>=18 and age<30:
    if gender == "M":
        print("wage per day is 700")
    elif gender =="F":
        print("wage per day is 750")
elif age>=30 and age<=40:
    if gender == "M":
        print("wage per day is 800")
    elif gender =="F":
        print("wage per day is 850")    
                
#13
num = int(input("Enter a number: "))

if num % 3 == 0 and num % 5 == 0:
    print("Fizz Buzz")
elif num % 3 == 0:
    print("Fizz")
elif num % 5 == 0:
    print("Buzz")
else:
    print(num)
#14
units = float(input("Enter electricity usage in units: "))

if units < 0:
    print("Invalid input. Usage cannot be negative.")
elif units < 100:
    cost = units * 5
    print(f"Total Electricity Cost: Rs {cost:.2f}")
elif units <= 300:
    cost = (100 * 5) + ((units - 100) * 8)
    print(f"Total Electricity Cost: Rs {cost:.2f}")
else:
    cost = (100 * 5) + (200 * 8) + ((units - 300) * 10)
    print(f"Total Electricity Cost: Rs {cost:.2f}")
