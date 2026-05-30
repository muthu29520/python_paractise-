# number=int(input("enter the number\n"))
# if number%5 == 0:
#     print('given numeber', str(number) , 'is divisible by 5')
# else:
#     print('given number is not divisible by 5')
# if number%2 == 0:
#     print ('even')
# else:
#     print('odd')

# age=int(input("enter the age\n"))
# if age>=18:
#     print ('your age', str(age) , 'eligible for vote') 
# else:
#     print('your are not eligible for vote')

# number_1=int(input("enter the number_1\n"))
# number_2=int(input("enter the number_2\n"))
# if number_1<=number_2:
#     print('number_2' , str(number_2) ,'is the largest number')
# else:
#     print('number_1' , str(number_1) ,'is the largest number')

# year=int(input("enter the year\n"))
# if (year % 4 == 0 and year % 100 != 0) or (year %400 ==0):
#     print(year, 'is the leap year')
# else:
#     print(year,'is not leap year')  
   
a=int(input('enter a num'))
if a>=100 and a<=999:
    print ("it is 3 digit number")
elif a<0:
    print(" it is negative number")
else:
    print (" it is not 3 didgit number")