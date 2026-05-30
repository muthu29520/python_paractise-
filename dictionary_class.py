# dic={"F_name":"Muthu",
#      "L_name":"Lakshmi",
#      "Age":26,
#      "Place":"Bangalore"}
# print(dic)

# dic["Mark"]=69
# print(dic)
# dic["Age"] =28
# print(dic)

# #1
# dic={"F_name":"Muthu",
#      "L_name":"Lakshmi",
#      "Age":26,
#      "city":"Bangalore"}
 
# dic["profession"]="Doctor"
# print(dic)
# dic["Age"]=40
# print(dic)
# print(dic["city"])

#2
# dic={"F_name":"Muthu",
#      "L_name":"Lakshmi",
#      "Age":26,
#      "city":"Bangalore",
#      "profeesion":"Doctor"}

# del dic["profeesion"]
# print(dic)
# print(dic["F_name"],dic["L_name"],dic["Age"])
# if "Age" in dic:
#     print (dic["Age"])
# else:
#     print("Age is not availble")

# #3
# li1=["one","Two","three"]
# li2=[1,2,3]
# dic1={li1:li2 for li1, li2 in zip(li1,li2)}
# print(dic1)

# #4
# dic={"F_name":"Muthu",
#      "L_name":"Lakshmi",
#      "Age":26,
#      "city":"Bangalore",
#      "profeesion":"Doctor"}
# dic.clear()
# print(dic)

#5
# dic1={"Student1":"Muthu","Student2":"Lakshmi"}
# dic2={"mark1":58,"mark2":97}
# dic3={**dic1,**dic2}
# print(dic3)

#6
name="Muthulakshmi"
d1={}

for i in name:
    if i in d1:
        d1[i] +=1
    else:
        d1[i] =1
print(d1)


name = "Muthulakshmi"
d1 = {}

for i in name:
    if i in d1:
        d1[i] += 1
    else:
        d1[i] = 1

print(d1)

        
#7
# Dict1={
#     "class":{
#         "Student":{
#             "name":"Muthu",
#             "mark":{
#                 "maths":78,
#                 "Science":56
#         }
#     }
# }
# }
# print(Dict1["class"]["Student"]["name"])

# #8
Dict1={
    "class":{
        "Student":{
            "name":"Muthu",
            "mark":{
                "maths":78,
                "Science":56,
                "History":95

               
        }
    }
}
}
print(Dict1["class"]["Student"]["mark"]["History"])


# #9
# Dict1["class"]["Student"]["mark"]["physics"]=100

# print(Dict1["class"]["Student"]["mark"])

# #10
# employee=["kelly","Emma"]
# defaults={"designation":"Developer","Salary":8000}
# var=dict.fromkeys(employee,defaults)
# print(var)

     