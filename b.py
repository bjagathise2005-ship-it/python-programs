# variables
# for string
def name():
    name = "jagadeesh"
    return name
print(name())

# for numbers
def num():
    num = 20
    return num
print(num())
# for float
def floati():
    floati = float(input("enter the float value:"))
    return floati
print(floati())
# declaration 
def two():
    x = 5
    y = 10
    sum = x+y
    return sum
print(two())
#age
def age():
    age = 18
    return(" Iam 20 years old",age)
print(age())
# pi ** for power the area formula is area = (pi*r**2)
def radi():
    pi = 3.14
    radius = 7
    area = pi*radius**2
    return(area)
print(radi())
#swappig fo two variables
def swap():
    a = int(input("enter the value of a:"))
    b = int(input("enter the value of b:"))
    temp = a
    a = b
    b = temp
    return("the swapping of two vaariables are"," a is ",a, "b is" ,b)
print(swap())
# fahrenheit calculations formula F = (c*9/5)+32
def fahrenheit():
    temperature_celsius = 25
    F = (temperature_celsius*3/2) + 32
    return ("temperature celsius is",F)
print(fahrenheit())
# variables
# def var():
name = "John"
age = 16
grade = "A in Maths"
print(name,'is',age ,"years old and scored ",grade)
# print(var())
def hour():
    minutes = 90
    one_hour = minutes//60
    balance_min = minutes%60
    return one_hour,"hour",balance_min,"minutes"
print(hour()) 
# grocery tems_price
def grocery():
    rice = int(input("enter the price for rice : "))
    wheat = int(input("enter the price for wheat : "))
    oil = int(input("enter the price for oil : "))
    print("the total cost is : ",rice+wheat+oil)
grocery()
#age calculator
def age():
    birth_year = int(input("enter the birth year:"))
    current_year = int(input("enter the current year:"))
    age =  current_year - birth_year
    return "your age is", age
print(age())
def first_name():
    first_name = "jaga"
    second_name = "deesh"
    print("your  first name is ",first_name)
first_name()
def peri():
    length = int(input("enter the length value: "))
    width = float(input("enter the value of width:"))
    perimeter = 2*(length + width)
    return "the area of the perimeter is",perimeter
print(peri())
def fruits():
    apple = int(input("enter the total number of apple are::"))
    banana = int(input("enter the total number of banana are::"))
    oranges = int(input("enter the total number of oranges are:"))
    print("the total number of fruits are:",apple+banana+oranges)
    print("the total number of apple is",apple,"nos")
    print("the total number of bananas are",banana,"nos")
    print("the total number of oranges are",oranges,"nos")
fruits()
def week():
    total  = 365
    week = 7
    tot_week = (total/week)
    print("the total number of week is:",tot_week,"weeks")
week()
def avg():
    maths = float(input("enter the Maths mark:"))
    english = float(input("enter the English mark:"))
    tamil = float(input("enter the Tamil mark:"))
    total_avg = ((maths+english+tamil)/3)
    print("the total average marks is:",total_avg)
avg()
def salary():
    salary = 5000
    bonus = 1200
    total_income = (salary+bonus)
    print("the total income is",total_income)
salary()
def centimeter():
    height = int(input("enter the height:"))
    one_meter = 100
    meter = height/one_meter
    print("your height is :",meter,"cm")
centimeter()
def discount():
    price_of_product = 100
    discount = 10
    dis = price_of_product-discount
    print("the dicount price is",dis)
discount()
def pagecount():
    tot_pages = 300
    pages_per_day = 20
    day_to_finish = tot_pages//pages_per_day
    print("the remaining pages are:",day_to_finish)
pagecount()

#random num check
import random
input = random.randint(1,100)
guessing_number = 25
print("the random number is:",input)
if(guessing_number==input):
    print("same")
else:
    print("not same")


    