# # from basics
# # swapping of two number 
# def swap():
#     a = int(input("enter the value of a:"))
#     b = int(input("enter the value of b:"))
#     temp = a
#     a = b
#     b = temp
#     return a,b
# print(swap())
# #swapping of three variable without using third variable
def swapp():
    a = 50
    b = 60
    c = 40
    a = a+b+c
    c = a-b-c
    b = a-b-c
    a = a-b-c
    return("1",a,b,c)
print(swapp())
# adding of two numbers
def add(a,b):
    c = a+b
    return "2", a,b
print(add(5,4))
# find the square of a number 
# def square():
#     a = int(input("enter the value of a"))
#     b = a*a
#     return b
# print(square())
#convert celsius to fahrenheit
# celsius = int(input("enter the celsius value:"))
# fahrenheit = (celsius*1.8)+32
# print(fahrenheit)
#calculate the area of circle
# r = float(input("enter the radius:"))
# area_of_circle = 3.14*(r*r)
# print(area_of_circle)
# convert hours to minute and seconds
# hour = int(input("enter the hour:"))
# minute1 = 60
# minute = hour*minute1
# print(hour,"hour =",minute,"minute")
# second1 = minute*60
# print("the second is:",second1,"seconds")
# #area of the triangle
# length = float(input("enter the length is:"))
# breadth = float(input("enter the breadth value:"))
# height = float(input("enter the value of height:"))
# rectangle = (0.5*length*breadth*height)
# print("the area of rectangle is ",rectangle)
# perimeter the rectangle
# length = float(input("enter the length :"))
# width = float(input("enter the width :"))
# rectangle =(length + width)*2
# print("the area of rectangle is",rectangle)
# convert meter to kilometer
# meter  = float(input("enter the kilometer"))
# kilometer= 1000 
# m_to_k = meter/kilometer
# print(m_to_k,"kilometers")
# calculate the simple interest
# principal = float(input("enter the principal:"))
# rate = float(input("enter the rate:"))
# timetaken = float(input("enter the timetaken:"))
# simple_interest = (principal*rate*timetaken)/100
# print(simple_interest)
# average of three numbers
# a = int(input("enter the value of a:"))
# b = int(input("enter the value of b:"))
# c = int(input("enter the value of c:"))
# average = (a+b+c)/3
# print(average)






############################!!!!!!!!!!!!!!!!!!!!!!@@@@@@@@@@@@@@$$$$$$$$$$$$$$%%%%%%%%%%%%%%^^^^^^^^^^^^^^^^^^^&&&&&&&&&&&********((((()))))______+++



# string concepts or string slicing

# name in reverse 
def name():
    name = "jagadeesh"
    return (name[::-1])
print(name())
# count the string
str = "jagadeesh"
print(len(str))

# # string equal
# a = input("enter the a str:")
# b = input("enter the b str:")
# if(a == b):
#     print("strings are equal")
# else:
#     print("not equal")

# string  concatenation 
str1 = "jaga"
str2 = "deesh"
print(str1+str2)

#check if a substring exist
str = "hello world"
sub = "world"
if sub in str:
    print("yes its occur")
else:
    print("it not occur")
    
# def check():
#     mainstr = input("enter the number")
#     sub = input("enter the sub :")
#     if sub in mainstr:
#         return("it's exist")
#     else:
#         return("it's does not exist")
# print(check())
# convert string to uppercase
str = "jagadeesh"
print("the uppercase letter is",str.upper())

# replace a word in string
s = "i like java"
print(s.replace("java","python"))

str = "I LOVE FRANCE"
print(str.replace("FRANCE","INDIA"))
#for counting the letters how many times occur in an input
s = "iaeiou aeiou aeiou aeuoi aeiou aeiou aeiuo"
count = 0 # for starting with initial value 
for ch in s: 
    if ch in "ch":
        count += 1
        print(count, end=" ")
# fffff
        
q = " aeiou aeiou aeiou aeuoi aeiou aeiou aeiuo aeiou "
tar = "ae"
count = 0
for q in q:
    if q in tar:
        count += 1
        print(count,end=" ")
        
# checking string is palindrome

# str1 = input("enter the str1:")
# str2 = input("enter the str2:")
# if(str1==str2[::-1]):
#     print("both are same")
# else:
#     print("no both are same")
    
# split a sentence into word
s = "india is our country"
print(s.split())

#####################################@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@##############################################@@@@@@@@@

#conditions(if/else)
# check the number is odd or even
# num = int(input("enter the number:"))
# if(num%2 == 0):
#     print("it is an even number:")
# else:
#     print("it is odd number")
    
# find the largest three numbers
# a = int(input("enter the number a:"))
# b = int(input("enter the number b:"))
# c = int(input("enter the number c:"))
# if(a>=b and a>=c):
#     print(" a is the largest ")
# elif(b>=a and b>=c):
#     print("b is the largest")
# else:
#     print("c is the largest")
    
# leap year
# year = int(input("enter the year:"))
# if(year%4 == 0):
#     print("this year is leap year")
# else:
#     print("not an leap year") 
# check positive and negative or zero
# num = int(input("enter the number:"))
# if(num == 0):
#     print("it is zero")
# elif(num>0):
#     print("it is an positve number")
# elif(num<0):
#     print("it is an negative number")
# # grade a student based on average marks
# a = int(input("enter the a value:"))
# b = int(input("enter the value b:"))
# c = int(input("enter the value c:"))
# age = (a+b+c)/3
# if(age >= 90 ):
#     print("O grade")
# elif(age >= 80 ):
#     print("A grade")
# elif(age >=70 ):
#     print("b grade")
# elif(age>=60):
#     print("C GRADE")
# elif(age>=50):
#     print("d grade")
# else:
#     print("fail")
 # check vowels or consonants
# char = input("enter the character:")
# vowels = "aeiou"
# # char = char.lower()
# if(vowels in char):
#     print(" vowels is present")
# elif(char.isalpha()):
#     print("it is alphabetic consonant")
# else:
#     print("it is consonants")
#check if a number is divisible  by 5 and 11
# num = int(input("enter the number :"))
# if(num%5==0):
#     print("it is divisible by 5")
# elif(num%11==0):
#     print("it is divisible by 11 ")
# else:
#     print("it is divisible by any other number ")
# #assign age group ,child,adult,teen
# age = int(input("enter the age :"))
# if(age<=12):
#     print("i think you are in childhood age:")
# elif(age<=19):
#     print("you are in now adult")
# elif(age>=20):
#     print("you are in now teen")
# else:
#     print("you are not categorical")
# # compare two strings
# str1 = input("enter the string 1:")
# str2 = input("enter the string 2:")
# if(str1 == str2):
#     print("both are equal")
# else:
#     print("both are not equal")
# # check if a number is between 10 and 15
# num = int(input("enter the number:"))
# if(num>=10 and num<=50):
#     print("it is between the 10 and 50")
# else:
#     print("it is not satisified the conditions")
    
##################################################################################@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#loops condition
#print from 1 to 100
# for i in range(1,100):
#     print(i,end="   ")
#print even numbers between 1 and 50
# num = int(input("enter the number:"))
# for i in range(1,num):
#     if(i%2 == 0):
#         print("this number is even number,",i)
# multiplication of a numbers 
# n = int(input("enter the number :"))
# for i in range(0,10):
#     print(i,"*",n,"=",i*n)
#sum of first 10 natural numbers
# sum = 0
# for i in range(0,11):
#     sum += i
#     print(sum)
# #factorial number 
# # num = int(input("enter the num:"))
# # fact = 1
# # for i in range(1,num+1):
# #     fact = fact*i
# #     print(fact)
# # reverse a number
# num = int(input("enter the number:"))
# rev = 0 
# length = len(str(num))
# print(length)
# for i in range(1,100):
    # print(i,end=" ")
# # print even numbers
# for i in range(1,50):
#     if(i%2 == 0):
#         print("it is even number")
#     else:
#         print("it is an odd number")
# # multiplication table of number
# a = int(input("enter the number:"))
# for i in range(0,10):
#     print(a,"*",i,"=",a*i)
# # sum of first 10 natural numbers
# count = 0
# for i in range(0,10):
#     count += i
#     print(count)
# 10 natural numbers
# b = 0
# a = (1,2,3,4,5,6,7,8,9,10)
# b += a
# print(b)
# factorial number
# a = int(input("enter the value:"))
# sum = 1
# for i in range(1,a):
#     sum = sum*i
#     print(sum) 
# fibonacci series
# fact = 1
# for i in range(1,6):
#     fact = fact*i
#     print(fact)
# reverse a  string
# num = int(input("enter the number:"))
# rev = 0 
# length = len(str(num))
# print(length)
# for i in range(1,100):
    # print(i,end=" ")
n = int(input("enter the number:"))
rev = 0

    

    