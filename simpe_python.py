#Formatting : If you add the content of the other type inside the string
'''a = 23
print("age is :",a)
print(f"My age is {a}")
b=10
a= 10
print(f"your total is {a+b}")
print(f"This is floating value {a:.3f}")'''
import math

#Capitalize : This capitalize the first letter of the string
'''txt = "hello world"
a ="abcdee"
#x = txt.capitalize()'''

#center : this will center the string with the given width
#x = txt.center(40)


#count : this will count the number of occurences of a substring in the given string
#x = a.count("e")


#y = a.islower()
#print(y)
#z = txt.islower()
#print(z)
#y = txt.isupper()
#print(y)



'''print(7 > 4)
print(10<5)'''


#+ - / * // ** %
'''x = 10
y = 3
print(x**y)

print(x+y)
print(x-y)
print(x*y)
print(x/y)
print(x%y)
print(x**y)
print(x//y)'''



#assignment operators
#=, +=, -=, *=, /=
#assignment operators
#=, +=, -=, /=, *=, //=, %=, **=

'''a= 12
a += 5
print(a)

a-=5
print(a)
a*=5
print(a)
a//=5
print(a)
a**=5
print(a)
a%=5
print(a)'''


#comparsion operators
#==, <=, >=, >, <, !=

#print(12==13)
#print(12!=13)
#print(12<13)
#print(12<=13)
#print(12>13)
#print(12>=13)


#x = 15
#print(10 < x< 20)


#logical operators :  used to combine conditional statements
#and, or, not

#print(12<15 and 15<20)
#print(12>15 and 15<20)
#in AND both should be true then the output will be true

#print(12>15 or 15<20)
#in OR if one is true then the output will be true

#print(not(12<15 or 15<20))
#invertor


#bitwise operators : used to compare binary number
# &, ~, <<, >>,^,|
# & = and
# | = or
# ~ = not
# ^ = xor

'''x = 6 #0110
y = 3 #0011
print(x & y) #0010 = 2
print(x | y)
print(~x)
print(x << 2)
print(x ^ y)
print(x >> 2)'''
#a = int(input("enter a number :"))
#b = int(input("Enter a number: "))
#if a > b:
#    print("A is greater than B")
#elif a == b:
#    print("A is equal to B")
#elif a< b:
#    print("A is less than B")


#age = int(input("enter your age :"))
#if age >= 18:
#    print("you are eligible to vote")
#else:
 #   print("you are not eligible to vote")#

#grade = int(input("enter your grade :"))
#if 35<=grade<65:
#    print("your grade is C")
#elif 65<=grade<80:

#elif 80<=grade<=95:
#    print("your grade is A")
#elif grade>= 95:
 #   print("your grade is ++A")
#else:
  #  print("fail")


#a = int(input("enter your number1 :"))
#b = int(input("enter your number2 :"))
#if a>b:
#    print("number1 is greater than number2")
#elif a<b:
 #   print("number2 is greater than number1")
#else:
 #   print("number1 is equal to number2")

#gender = input("enter the gender :")
#if gender == "male":
 #   print("good morning sir")
#elif gender == "female":
 #   print("good morning mam")
#else:
 #   print("who the hell")


'''a = int(input("enter your number :"))
if a%2 == 0:
    print("even")
else:
    print("odd")'''

'''a= int(input("enter the temprature :"))
if a<0:
    print("freezing")
elif 0<=a<10:
    print("very cold")
elif 10<=a<20:
    print("cold")
elif 20<=a<30:
    print("pleasant cold")
elif 30<=a<40:
    print("hot")
elif a>=40:
    print("very hot")'''




#List : are used to store the multiple values in the single variable
'''a = ["Rachit", "Vaihnavi", "aryan"]
print(len(a))'''
#tells us the length

'''a=["uwu", "unu", "uvu", 12]
print(type(a))'''
#tells us datatype
'''a=["uwu", "unu",'uvu' ]
print(a[1])'''


#TUPLES : are used to store the multiline values in the single variable but tuples are immutable
'''a=(1, "Rachit","abc","qwe", True)
print(a)
print(type(a))
print(a[1:3])'''


#SETS : are used to store the multiple values in the single varible but sets are unordered and unindexed
'''a={1,2,3,4,5, "rachit", "uwu"}
print(a)
print(type(a))'''


#DICTIONARY : are used to store the multiple values in the single variable in key : value pair
'''a={"Name" : "Rachit", "Age": 21,"College":"ABC"}
print(a["College"])
print(a["Age"])
print(a["Name"])'''


#LOOPS :
#while loop:
'''i=7
while i < 8:
    i+=1
print(i)'''

''''count=10
while count >0:
    if count %2 == 0:
        print(f"{count} is even")
    else:
        print(f"{count} is odd")
    count-=1'''


#FOR LOOP :
'''nums=[1,2,3,4,5,6,7,8,9]
for num in nums:
    if num % 2 == 0:
        print(f"{num} is even")
else:
    print(f"{num} is odd")'''


'''for i in range(1,11,2):
    print(i)'''
#here 2 means the numbers that are skipped
'''for i in range (10,20,3):
    print(i)'''


#create a code for student grades
#inside array multiple students marks told
#according to their particular number marks will be decided
#hint: use for loop and if else
# List of students' marks
marks = [95, 82, 67, 54, 40, 29]

# Loop through each student's marks
'''student_marks ={"x": 62, "y": 75, "z":83, "w": 23, "neha":45, "rahul":55,"priya": 35}
for student, marks in student_marks.items():
    if marks >=90:
        grade = 'A+'
    elif marks >= 80:
        grade = 'A'
    elif marks >=70:
        grade = 'B+'
    elif marks >=60:
        grade = 'B'
    elif marks >=50:
        grade = 'C'
    else:
        grade = 'F'
    print(f"{student} scored {marks} and grade {grade}.")'''


#FUNCTIONS : block of code, reusability, we define fn with def
'''def abc():
    print("hello world")
abc()
abc()'''
#look out for spacing

#here name is parameter inside the ()
'''def abc(name):
    print(f"greetings {name}")
abc("dimpal")
abc("prachi")
abc("nikita")
abc("apurva")'''

'''def square(num):
    return num*num
result = square(5)
print("Square is", result)`

def sum(number1, number2):
    return number1 + number2
result = sum(3, 4)
print("the sum is", result)'''


#task
#write a python code on book system
#make function and store the data in dictionary atleast five books
#user call the number of the book and that book need to be display

'''def book_system():
    books = {
        1: "x",
        2: "y",
        3: "z",
        4: "w",
        5: "v"
    }
    number = int(input("\nEnter the book number: "))
    if number in books:
        print(books[number])
        #here (books[number]) is from disctionary
    else:
        print("The book number does not exist")
book_system()'''


#modules : use someone elses code and import into our own
'''import py
print(py.greet("x"))'''

#for random values
'''import random
print("random number between 1 - 10: ", random.randint(1, 10))
colors = ["red", "green", "blue", "yellow", "purple"]
print("random colours:",random.choice(colors))'''

'''import random
name= ["dimpal", "prachi", "nikita", "apurva"]
print("player's name:", random.choice(name))
skills = ["mage", "heavy lifter", "theif","bag carrier", "healer"]
print("random skill:", random.choice(skills))
weapon=["sword", "bow","wooden sword","mage hat","healers staff","staff"]
print("random weapon:", random.choice(weapon))'''


'''import datetime
today = datetime.date.today()
print("todays date:",today)
now = datetime.datetime.now()
print("current time:",now)

import sys
print("python version",sys.version)
print("platform",sys.platform)'''

'''import maths
print("power of 2`3: ",pow(2,3))
print("square root of 25:",math.sqrt(25))
print("value of pi:",math.pi)
print("ceil of 4.3:",math.ceil(4.3))
print("floor of 4.8:",math.floor(4.8))'''



'''a =[ "paper", "scissor", "rock"]
b = ["paper", "scissor", "rock"]
print("nolan : rock paper scissor shoot= ", random.choice(a))
print("helen: rock, paper, scissor shoot= ", random.choice(b))
if a=="paper":,b=="rock":
print("paper wins!")
elif a=="scissor",b=="rock":
print("rock wins!")
elif a=="rock",b=="paper":
print("paper wins!")'''



#task
#create a function take random value using random module
#check if the value is positive or negative and print it
#check if the value is divisible with 5 or not and print it
#check if the number is even or odd



'''import random
def value():
    value = random.randint(-100,100)
    print(f"generated value: {value}")
    if value > 0:
        print("the value is positive")
    elif value < 0:
        print("the value is negative")
    else:
        print("the value is zero")
value()'''

#classes also known as blueprint , run multiple codes, objects are in classes, blueprint for creating objects

#whats a innit method???
'''class calculator:
    def add(self, a, b):
        return a+b
class abc:
    def __init__(self, name, age):
        self.name = name
        self.age = age
p1 = abc("x", 23)
print(p1.name, p1.age)
print(p1.age)


class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def greet(self):
        print(f"my name is {self.name} and my age is {self.age}")
result = person("x",23)
result.greet()



class calculator:
    def add(self, a, b):
        return a+b
    def sub(self, a, b):
        return a-b
    def mul(self, a, b):
        return a*b
    def div(self, a, b):
        return a/b

class Calculator:
    def __init__(self, a, b):
        self.a, self.b = a, b

    def add(self): return self.a + self.b
    def sub(self): return self.a - self.b
    def mul(self): return self.a * self.b
    def div(self): return self.a / self.b'''

#create class named as rectangle
#there is attributes in it lenght and width
#there is method named as area which return area of rectangle
#get input from user for a and b
#area = length*width
#return area
#l=float(input("enter length:"))
#w=float(input("enter width:"))
#area= rectangle

'''class car: #here car is class
    def __init__(self,brand,colour):
        self.brand = brand #attribute
        self.colour = colour #Attribute
    def drive(self): #method
        print(f"{self.colour} {self.brand} is driving")
#object
car1 = car("BMW","black")
car2 = car("tesla", "white")
car1.drive()
car2.drive()


class Icecream:
    def __init__(self,flavour, toppings): #position of flavour and toppings also depend on this
        self.toppings = toppings
        self.flavour = flavour
    def select(self):
        print(f"{self.flavour} {self.toppings}")
icecream1 = Icecream("chocolate", "sprinkles")
icecream1.select()'''

#Four pillars of oops:
#Encapsulation : to protect our data
'''class Person:
    def __init__(self,name,age):
        self.name = name
        self.__age = age
    def greet(self):
        print(f"{self.name} {self.__age}")
person1 = Person("dimpal",23)
person1.greet()


class Person:
    def __init__(self,name,age):
        self.name = name
        self.__age = age
p1=Person("dimpal",23)
print(p1.name)
print(p1.__age) #this will cause an error

class Person:
    def __init__(self,name,age):
        self.name = name
        self.__age = age
p1 = Person("dimpal",23)
print(p1.name)
print(p1._Person_age)'''




#inheritance :child class gets properties of parent class
'''class Animal:
    def speak(self):
        print("Animal speaks")
class Dog(Animal):
    def speak(self):
        print("Dog barks")
dog = Dog()
dog.speak()'''



#polymorphism : same function name , different behaviour, many forms
'''class Cat:
    def sound(self):
        return "Meow"
class Dog:
    def sound(self):
        return "Woof"
for animal in [Cat(),Dog()]:
    print(animal.sound())'''


#abstraction : hiding details, showing only necessary details
'''class animal:
    def speak(self):
        print("animal make different sound")
class dog(animal):
    def speak(self):
        print("dog barks")
class cat(animal):

            def speak(self):
                print("cat meows")
for pet in (dog(),cat()):
    pet.speak()'''



#PANDAS :  library of python for data manipulation and analysis
'''import pandas as pd
data = [10,20,30,40]
s=pd.Series(data)
print(s)

import pandas as pd

data = {
    'name': ["uwu", "unu", "uvu"],
    'age': [21, 22, 12],
    'marks': [90, 98.22, 85]  # added a third mark
}

df = pd.DataFrame(data)
print(df)
print(pd.__version__)


a = [1,2,3]
myvar = pd.Series(a, index=['x','y','z'])
print(myvar)


calories = {"day1": 420, "day2":380, "day3": 390}
myvar = pd.Series(calories)
print(myvar)


marks = {"maths" : 90,"science": 85, "english":78}
myvar = pd.Series(marks)
print(myvar)
print(type(85))'''


