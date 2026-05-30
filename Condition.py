# mark=int(input('enter the mark\n'))
# if mark < 50:
#     print('fail')
# elif mark >=75 and mark <= 89:
#     print ('Grade B')
# elif mark >= 50 and mark <= 74:
#     print ('Grade C')
# else:
#     print('Grade A')

if __name__ == '__main__':
    n = int(input().strip())
    if n%2 !=0:
        print("Werid")
    else:
        if n>=20:
            print("Not Werid")
        elif n in range (6,20):
            print("Werid")
        else:
            print("Not Werid")
   