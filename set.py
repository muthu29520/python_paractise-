fruits={"apple","banana","mango","orange"}
print(fruits)
fruits.add("grape")
print(fruits)
fruits.remove("banana")
print(fruits)
fruits.remove("mango")
print(fruits)

#2
set1={2,5,6,8}
set2={7,5,3,1}
union=set1|set2
print(union)

#3
set1={2,5,6,8}
set2={7,5,3,1}
intersection=set1 & set2
print(intersection)

#4
set1={2,5,6,8}
set2={7,5,3,1}
differ=set1-set2
print(differ)

#5
set1={2,5,6,8}
set2={7,5,3,1}
set3=set1.symmetric_difference(set2)
print(set3)

#6
li=[43,78,92,5,4]
set=set1.update(li)
print(set1)

#7
set1={2,5,6,8}
set2={7,5,3,1}
a=set1.difference_update(set2)
print(set2)

#8
set1={2,5,6,8}
set1.difference_update({2,5})
print(set1)

#9
set8={2,5,6,8,}
set9={8,5,6}
b=set9.issubset(set8)
print(b)

#10
c=set8.issuperset(set9)
print(c)


