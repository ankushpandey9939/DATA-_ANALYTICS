#                         DAY-01  (10-11-2025)

# if 5>2:
#     print("Five Is Greater Than Two")

# x=5
# y=2
# print(x+y)
# print(x-y)
# print(x*y)
# print(x/y)

# print('Hello world')

# x=8
# y="Ankush"
# print(x)
# print(y)

# x=8
# y="Ankush"
# print(type(x))
# print(type(y))

# x=5
# y=4
# print(bool(x+y))
# print(bool(x+y))

# x=y=z="apple"
# print(x)
# print(y)
# print(z)

# fruits=["apple","banana","cherry"]
# x,y,z=fruits
# x=y=x=fruits
# fruits=[2,4,7,8,34,50]
# print(x)
# print(y)
# print(z)
# print(fruits)
# print(type(x))
# print(fruits)
# print(type(fruits))

# x="This Is Python"
# print(x)

# x="python"
# y="is"
# z="good"
# print(x,y,z)

# print("!! Hello World !!")



# x="Good"
# # global var
# def my_function():
# # Function Opening
#     print("Python Is "+ x)
#     #action
# my_function()
# # function Closing
# print("Python Is "+ x)


# def my_function():
#     global x
#     x="Good"
# my_function()
# print("Python Is "+ x)


# x="Good"
# def my_function():
#     print("Python Is "+ x)
# my_function()


#                 DATA TYPE

# x=5
# print(type(x))

# x=5.6
# print(type(x))

# x=1j
# print(type(x))

# x={"Apple","Banana"}
# print(type(x))

# x="Good"
# print(range)


# x=10
# y=5
# print(x+y)
# print(x-y)
# print(x*y)
# print(x/y)
# print(x%y)
# print(x**y)
# print(x//y)


#                 List

# my_list=["Apple","Banana"]
# print(type(my_list))
# print(my_list)
# print(len(my_list))

# my_list=["Apple","Banana","Cherry"]
# print(my_list[1])
# print(my_list[-1])


# my_list=["Apple","Banana","Cherry","Mango","Lemon","Coconut"]
# # print(my_list[2:5])
# print(my_list[-5:-2])



# my_list=["Apple","Banana","Cherry","Mango","Lemon","Coconut"]
# my_list[1]="Tomato"
# print(my_list)



#                         DAY 02    (11-11-2025)

# print("Hello")
# print("Good Morning")


# my_list=["Apple","Banana",1,3,5,7]
# my_list[2:5]="abc"
# # my_list[2]="abc"
# print(my_list)


# my_list=[1,2,4,5,6]
# # my_list.insert(2,3)
# # my_list.insert(2,"Ankush")
# my_list.append("Ankush")
# print(my_list)


#          Two-list Extend
# list1=[1,2,3]
# list2=[4,5,6]
# list1.extend(list2)
# print(list1)


#          REMOVE

# list1=[1,2,3,"Apple",4,5,6]
# list1.remove("Apple")
# print(list1)


# list1=[1,2,3,"Apple",4,5,6]
# list1.pop(3)
# print(list1)


#          TASK-01 {Use Insert,Append,extend,Remove,Pop}

# list1=[1,2,3,4,5,6]
# list2=[7,8,9]
# print(list1)
# list1.insert(3,"apple")
# print(list1)
# list1.append("banana")
# print(list1)
# list1.remove("apple")
# print(list1)
# list1.pop(6)
# print(list1)
# list1.extend(list2)
# print(list1)
# list1.clear
# print(list1)



# list1=[]
# list1.append(1)
# print(list1)
# list1[0]="Hello"
# print(list1)


#                 LOOP'S LIST'S

# list1=[1,2,3,4,5,6]
# for x in list1:
#     print(x)



# list1=[1,2,3,4,4,4,5,6]
# for x in list1:
#     print(x)


#             SORT
            
#     For Accending

# list=[2,5,1,4,8]
# list.sort()
# print(list)


#     For Decending

# list=[2,5,1,4,8]
# list.sort(reverse=True)
# print(list)



#                     STRING

# text="Hello Python"
# print(text.upper())
# print(text.lower())
# print(text.strip())
# print(text.replace("Python","World"))
# print(text.split())


#                     FORMATE STRING

# Name="Ankush"
# Age=18
# print(f"My name is {Name} and My age is {Age}")

                    
#                     COMPARISON OPERATOR'S

# x=5
# x+=3
# print(x)

# x=5
# x-=3
# print(x)

# x=5
# x*=3
# print(x)

# x=5
# x/=3
# print(x)

# x=5
# x%=3
# print(x)

# x = 5
# y = 10
# print(x==y)

# x = 5
# y = 10
# print(x!=y)

# x = 5
# y = 10
# print(x>y)

# x = 5
# y = 10
# print(x<y)

# x = 5
# y = 10
# print(x>=y)

# x = 5
# y = 10
# print(x<=y)

#                         LOGICAL OPERATOR'S

#                         IDENTITY OPERATOR'S

# x = 8
# y = x
# print(y)

# x = 8
# y = x
# z=10
# print(y)
# print(z is x)

# x = 8
# y = x
# z=10
# # print(y)
# print(x is y)
# print(x is not y)


                           
#                             PYTHON TUPLES
# A tuple is an ordered collection of iteams, similar to a list, but immutable (cannot change elements).
#   tuples are defined using parentheses
                            
                            
                            
#                             PYTHON SET'S
# A set is an unordered collections of unique iteams.   
#  >sets do not allow duplicates  
#  >sets are defined using curly braces

# #Creting A Set
# colors = {"red","green","blue"}
# print(colors)

# #Adding Elements
# colors.add("yellow")
# print(colors)

# #Removing Elements
# colors.remove("green")
# print(colors)

# #Iteratiing Through Set
# for color in colors:
#     print(color)



#                             PYTHON DICTIONATIES
# A dictionary is an unordered collection of key-value pairs
#  > Keys must be unique and immutable (string,number,tuples).
#  > Values Can Be any data type
#  > Dictionaries are defined using curly braces{} with key: value.


# #CREATING A DICTIONARY
# student={
#     "Name":"Ankush",
#     "Age":18,
#     "Grades":"A+"
# }
# print(student)

# # #ACCESSING VALUE
# # print(student["Name"])
# # print(student.get["Age"])

# #ADDING/UPDATING VALUES
# student["Age"] = 18
# student["city"] = "delhi"
# print(student)

# #REMOVING ITEAMS
# student.pop("grade")
# del student["city"]
# print(student)

# #ITARATING THROUGH DICTIONARY
# for key,value in student.items():
#     print(key,":",value)


#                                 IF & ELSE IN PYTHON

# age = 20
# if age>=18:
#     print("You Are Adult")
# else:
#     print("You Are Not Adult")



#                                 DAY-03 (12-11-2025)
                                                        

#                             THE IF..ELIF...ELSE STATEMENT

# We Can Check Multiple Conditions Using elif {else if}.


# marks = 85
# if marks>=90:
#     print("Grade A+")
# elif marks>=80:
#     print("Grade A")
# elif marks:
#     print("Grade C")
# else:
#     print("Grade C")

#                 NASTED IF

# x = 15
# if x > 10:
#     print("X Is Greater Than 10")
#     if x > 20:
#         print("X Is Also Greater Thab 20")
#     else:
#         print("X Is Not Greater Than 20")



#     QUESTION-01 "Write A Program That Checks If A Number Is Even Or Odd"


# x = 10
# if x % 2 == 0:
#     print("Even Number")
# else:
#     print("Odd Number")



# x = 20

# if x>=18:
#     print("Congratulations !!  You Are Eligible To Driving")
# else:
#     print("Sorry !! You Are Not Eligible To Driving")



#                         PYTHON FOR LOOP'S

#  A for loop in python is used to iterate (repeat) over a sequence such as a list, string, tuple, or range.


#  Iterating Over A String

# word="Python"
# for letter in word:
#     print(letter)
 

#  Using Range In For Loops
# The Range () function generates a sequence of numbers.

# for i in range(5):
#   print(i)



#     You Can Also Use Range (Start, Stop, Step)

# for i in range(1, 10, 2):
#     print(i)


#  Nested For Loops
# You Can Put a For Loop inside another for Loop
# for i in range(1, 4):
#     for j in range(1, 3):
#         print(f"i={i},j={j}")



#  Using Break In For Loop

# for i in range(1, 6):
#     if i == 4:
#         break
#     print(i)

#  Using Continue In For Loop
# for i in range(1, 6):
#     if i == 3:
#         continue
#     print(i)

#                     PRACTICE QUESTIONS

# for i in range(1, 21):
#     print(i)

# for i in range(1, 31):
#     if i % 2 == 0:
#         print(i)

# for i in range(0, 1):
#     for j in range(0, 2):
#         for k in range(0, 2):
#             print(f"i={i}, j={j},k={k}")  

# for i in range(1, 10):
#     if i == 5:
#         continue
#     print(i)



#                                PYTHON FUNCTIONS

#   Defining A Function
# Use The Def Keyword To Define A function

#  SIMPLE FUNCTION (CALLING FUNCTION)
# def greet():
#     print("Hello, Python!")
# greet()



# FUNCTION WITH PARAMETERS  

# def greet(name):
#     print(f"Hello, {name}!")
# greet("Ankush") 
# greet("Babu")  


#     #FUNCTION WITH RETURN VALUE 
# def add(a, b):
#     return a + b 
# result = add(5, 3)  
# print(result)
 

#     #FUNCTION WITH DEFAULT PARAMETERS   
# def greet(name="Student"):    
#     print(f"Hello, {name}!")    
# greet()
# greet("Ankush")

#  #SCOPE OF VARIABLE
# x = 10
# def my_func():
#     y = 5
#     print("Inside",x,y)
# my_func()
# print("Outside:",x)



#    PRACTICE QUESTION

# def greet(name):
#     print(f"Hello,{name}")
# greet("Hello")


# def add(a, b):
#     return a + b
# result = add(2, 4)
# print(result)


# x = 20
# def my_func():
#     y = 20
#     print("Inside Value :",x,y)
# my_func()
# print("Outside Value :",x)




#                         OOPs IN PYTHON (BASIC)
#    OOPs - Object-Oriented-Programming_System ---> Organizing code classes and objects.

#  CLASS AND OBJECT

# #Class
# class Car:
#     def __init__(self,brand,color):
#      self.brand = brand   #Atteinute
#      self.color = color   #Attribute
#     def drive(self):      #Method
#      print(f"{self.color} {self.brand} is driving 🚗")
# #Object
# car1 = Car("BMW" , "Black")
# car2 = Car("Tesla" , "White")

# car1.drive()
# car2.drive()


#                                     DAY - 04 (13/11/2025)

# print("Hello Ankush")
# print("Good Morning")

#                                      ARRAY'S IN PYTHON

#   In Python, an array is a colloction of items of the same type. 

# #Using Array Module 

# import array
# number = array.array('i',[1,2,3,4,5])
# print(number)



# Accessing Array Elements   

# import array
# number = array.array('i',[1,2,3,4,5])
# print(number[0])
# print(number[3])



#                                      RANDOM NUMBER'S IN NUMPY
#   Numpy offers the random module to work with random number's.    


#   #GENERATE RANDOM NUMBER'S  (EXAMPLE LOTTRY GAME'S)
# from numpy import random
# x = random.randint(100)
# print(x)


#  GENERATE RANDOM FLOAT

# x=random.rand()
# print(type(x))
# print(x)



# GENERATE RANDOM ARRAY

#    #  #1 D ARRAY
# from numpy import random
# # x=random.randint(100, size=(5))
# # print(x)

#    # #2 D ARRAY
# # x=random.randint(100, size=(3,5))
# # print(x)

#    # #3 D ARRAY
# # x=random.randint(100, size=(2,3,5))
# # print(x)

#     # # #4 D ARRAY
# # x=random.randint(100, size=(2,3,4,5))
# # print(x)



#   Genertate Random Choice From An Array

# from numpy import random
# # # x  = random.choice([3, 5, 7, 9])
# # # print(x)

# # x  = random.choice([3, 5, 7, 9] , size=(5))
# # print(x)

# x  = random.choice([3, 5, 7, 9] , size=(5, 6, 7))
# print(x)

#                                         PANDA'S IN PYTHON  { NOT INSTALLED IN SYSTEM }

# Pandas is a Python library designed for data manipulation and analysis.
#   The name "Pandas" comes from "panel data".Which refers to multidimensional srructured data sets.
#   It is built on top of Numpy, so it supports fast mathematical operators.
#   Pandas is widely in Data Science, Machine Learning, Finance statistics, and Research.


#   # CREATING A SERIES

# import pandas as pd

# data = [10, 20, 30, 40]
# s = pd.Series(data)

# print(s)


#    # Creating A DataFrame

# import pandas as pd 

# data={
#     "Name":["Alice","Bob","Charlie","David"],
#     "Age":[24,27,22,32],
#     "City":["Delhi","Mumbai","Bihar","Kolkata"]
# }

# df = pd.DataFrame(data)

# print(df)


#   # FROM A NumPy ARRAY
# import numpy as np
# arr = np.array([10, 20, 30, 40, 50])
# import pandas as pd
# s = pd.Series(arr)
# print(s)

# import pandas as pd
# df = pd.read_csv('crocodile_dataset (1).csv')
# print(df.head(50))