# name=input("enter your name:")
# if name=="zeena":
#     print("hello"  +name)
# else:
#     print("hello defaend your self?")
from tkinter.font import names

#

#
# name="zeena"
# age=19
# print("name is:",name,"age is:", (age))
# print ("2006","02","22", sep="/")
# print ("hello",end="***")
# print("zeena")
#
# name="zeean"
# name2=name
# print(name,name2)
#
# name="dhaher"
# print(name2,name)
# name, age, height="ali",19,65
# print (name, age,height)
# x=y=t=14
#
# age=30
# hight=65.9
# print(type(age), type (hight))

# my_add=" zeena dhaher "
# print(my_add[1:4])
#
# text=input("enter the string :")# ندخل من الشاشه السوده
# length=len(text)#نحسب الطول
# print("length of string :",length)
# #نحول الكبير والصغير
# print ("uppercase",text.upper())
# print("lower",text.lower())
# 
# words=text.split()# نحسب عدد الكلمات استخدمت هاي الميثود حتى الجمله الى كلمات
# print("number of worde:",len(words))
# 
# search_word=input("enter the word to serch:")#التحقيق من وجود كلمه معين
# if  search_word in text:
#     print("the word present in string ")
# else:
#     print("the word not peresent in the string ")
# 
# 
# 


text =input("enter the string :")# ندخل من الشاشه السوده
length=len(text)#نحسب الطول
print("length of string :",length)
print ("uppercase",text.upper())
print("lower",text.lower())

words=text.split()# نحسب عدد الكلمات استخدمت هاي الميثود حتى الجمله الى كلمات
print("number of worde:",len(words))

search_word=input("enter the word to serch:")#التحقيق من وجود كلمه معين
if  search_word in text:
     print("the word present in string ")
else:
     print("the word not peresent in the string ")
     list=["zeena","maha","ddd"]
     print(list)
     tuple=("maha","zrz","hhg")
     print(tuple)