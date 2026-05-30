#add two number return sum

# def add_two_value(a,b):
#     result=a+b
#     return result

# output = add_two_value(5,7)
# print(output)

#check even or odd

# def Odd_Even(a):
#     if a%2==0:
#         print("even")
#     else:
#         print("odd")

# a=int(input("enter the value\n"))
# Odd_Even(a)

#find the largest number

# def largest_number(a,b):
#     if a>b:
#         return a
#     else:
#         return b

# print(largest_number(8,10))



def factorial(n):
    value=1
    for i in range(1,n+1):
        value=value*i
        print(value)
        
x=factorial(5)
print(x)


# def name (a):
#     temp=0
#     for i in a(str[::-1]):
#         temp=i
#         print(temp , end="")
#     # print(a[::-1])
#     # print(a[1:4])
#     # print(a[::1])
# b=str(input("enter the name\n"))
# name(b)


        