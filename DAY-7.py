# #POLYMORPHISM =
# #COMPILE TIME(Overloading)
# class Math:
#     def add(self,a,b,c=0):
#         print(a+b+c)
# m=Math()
# m.add(5,2,1)
# m.add(5,2,3)
# #RUNTIME (Over ridding)
# class Dog:
#     def sound(self):
#         print("Bark")
# class cat:
#     def sound(self):
#         print("meow")
# obj=Dog()
# obj.sound()
# obj=cat()
# obj.sound()

# #Encapsulation =Hidding the data,acess through methods
# class Box:
#     def __init__ (self):
#         self.__item="Monday"
#     def show(self):
#         print(self.__item)
# b=Box()
# b.box()

# #ABSTRACTION =what an object does,not how it does
# class mobile():
#      def call(self):
#          print("calling..")
# m=mobile()
# m.call()

#EXCEPTION HANDLING
#USING TRY,EXCEPT,FINALLY
#normal raising error
# a=10
# b=0
# print(a//b)#zero division error

#to avoid exception or error
# a=10
# b=0
# try:
#     print(a//b)
# except Exception:
#     print("cant div by 0")
# print("hiii")
# print("byee")
#If we need to know what the exception name w/o raising error
# a=10
# b=0
# try:
#     print(a//b)
# except Exception as e:
#     print("cant div by 0",e)
# print("hiii")
# print("byee")

#Value error
# try:
#     a=int(input("Enter a num:"))
#     b=int(input("Enter a num:"))
#     print(a//b)
# except ZeroDivisionError:#only handle zero divide error
#     print("cant div by 0")
# except ValueError:#ohandle only  error
#     print("enter correct value")

# print("hiii")
# print("byee")
# #FINALLY
# try:
#     a=int(input("Enter a num:"))
#     b=int(input("Enter a num:"))
#     print(a//b)
# except ZeroDivisionError:#only handle zero divide error
#     print("cant div by 0")
# except ValueError:#ohandle only  error
#     print("enter correct value")
# finally:
#     print("this is finally block")

#NOTE Exception can handle any error
# try:
#     a=int(input("Enter a num:"))
#     b=int(input("Enter a num:"))
#     print(a//b)
# except ZeroDivisionError:#only handle zero divide error
#     print("cant div by 0")
# except Exception:#Handle all the error
#     print("enter correct value")

# print("hiii")


#take protected val from parent
# class Acc:
#     a=10
#     _b=20
# class oft(Acc):
#     def z(self):
#         print(self.__b)
# obj=Acc()
# print(obj._b)

#practice
#
# class Acc:  
#     a=10
#     _b=20
#     __c=30
# class oft(Acc):
#     def z(self):
#         print(self.__c)
# obj=oft()
# print(obj.__c)
    
     
# # class c:
# #     def z(self):
# #         print(self._b)
# # obj=oft()
# # obj=Acc()
# # print(obj.a)
# # print(obj._b)
# # print(obj.__c)

#Lambda filter
#To print even number
num = [1,2,3,4,7,9,11]
add = list(filter(lambda a: a %2 == 0,num))

print(add)

#Anonymous Function
#Lambda Function
add=lambda a,b:a+b
print(add(100,200))

#Example    USing if
add=lambda a,b:"Hii" if a+b>100 else "bye"
print(add(100,200))

#Sort
nums=[3,1,4,2,5,6]
nums.sort(key=lambda x:x)
print(nums)

#PACKAGES
#numpy
import numpy as np
arr=np.array([10,20,30])
print(arr)

#range
arr=np.array([10,20,30])
print(arr)
z=np.zeros(5)
print(z)
o=np.ones(5)
print(o)
kk=np.arange(1,10,2)
print(kk)
