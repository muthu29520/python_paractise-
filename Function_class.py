# def my_details():
#     print("name:","Muthulakshmi")
#     print("age:",25)
#     print("genter:","Female")
#     print("location:","bangalore")
# my_details()

# def calculation(a,b):
#     add=a+b
#     print("addition=",add)
#     sub=a-b
#     print("subraction",sub)
#     mul=a*b
#     print("Multiplication",mul)
#     division=a%b
#     print("division",division)
#     reminder=a/b
#     print("reminder",reminder)

# calculation(5,8)

#2

# def even(a):
#     for i in range a:
#         if i%2==0:
#             print("even")
#         else:
#             print("odd")

# even(10)

#1
# def max_num(a,b,c):
#     A=max(a,b,c)
#     print(A)

# max_num(4,8,56)

# #2
# def sum(A,B,C):
#     total=A+B+C
#     print(total)

# sum(4,7,3)

 #3
# def mul(li1):
#     total=1
#     for i in li1:
#         total=total*i
#         print(total,end=" ")
# mul([3,4,2])

#4
# def factorial(a):
#     total=1
#     for i in range(1,a+1):
#         total=total*i
#         print(total,end=" ")

# factorial(5)

#5
# def even_number(list1):
#     for i in list1:
#         if i%2==0:
#             print(i , " is the even number in the list")

# even_number([4,23,7,1])


# add_lambda=lambda x,y:x+y
# print (add_lambda(3,5))

# # map fuction
# number=[1,4,5,7,8]
# squared=list(map(lambda x: x**2,number))

# print(squared)

# #filter function

# num=[4,6,1,7,9,11]
# even_num=list(filter(lambda x: x%2==0,num))
# odd_num=list(filter(lambda x:x%2 !=0,num))
# print(even_num)
# print(odd_num)

# # Reduce

# from functools import reduce
# number1=[1,2,3,4]
# product=reduce(lambda x,y : x*y ,number1)
# print(product)


# square and cube

# num=[3,2,5,6]
# square=list(map(lambda x: x**2, num))
# print(square)
# cube = list(map(lambda x: x**3 , num))
# print(cube)

# # even & odd 
# num1=[4,63,11,72,94,15]
# even_num=list(filter(lambda x: x%2==0,num))
# print(even_num)

# odd_num=list(filter(lambda x:x%2 !=0,num))
# print(odd_num)

# #3

# num_1=[4,6,3,1,8]
# num_2 =[3,5,6,21,10]

# two_list=list(map(lambda x,y: x+y ,num_1,num_2))
# print(two_list)

# sort tuples

tup=(3,6,8,1,4)
li1=list(tup)
var =sorted(tup,key=lambda x : x)
print(tuple(var))