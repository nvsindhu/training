#advanced data types
"""
a=[1,2,3]
print(type(a))
a=[1,2,3,True,5+6j]#a+bi is complex form
print(a)
print(type(a))
"""
#list stores multiple heterogeneous data
"""
a=[1,2,3]#a+bi is complex form
print(a)
print(type(a))
#list stores ordered collection of data
a.append(60)#used to add in list but only at last position
print(a)
#list is mutable
a.pop()#used to delete and if position is not given last will be deleted
print(a)
a.pop(2)#position given ,so index 2 element will be deleted
print(a)
a.insert(3,50)#can insert element in required position
print(a)
a.remove(2)#remove is used to remove specipic element 
print(a)
a=[1,2,3]
b=[13,34,20]
c=a+b#both lists will merge
print(c)
b.extend(a)
print(b)
d=sorted(a)#for complex and boolean sort is not applicable
print(d)
b.sort()
print(b)
"""
"""
#replacing element in list 
a=[2,4,6 , 8,4.56]
#  0 1 2/0 1 2
print(a)
a[2]=5.643
print(a)
"""
#slicing
"""
#a[1:]-->it takes until end and starts from index 1
#a[1:3]-->it takes until 1 to 2 (end-1)
#a[0:4:1]-->skip 1
#a[ : :2]-->skips 2 and start 0 and end= len(a)
print(a[1: ])
print(a[1:4])#end is (end-1)
print(a[0:4:2])
print(a[ : :2])#here step 1 given means it wont skip as (see up)
#in this case list is multiplied multiple times
v=[3,2]*10
print(v)

a=[1,34,56]
b=list(a)#assigning
print(a)
print(b)
a.append([1,3,6])
print(a) #o/p:[1, 34, 56, [1, 3, 6]]
         #     integers     list      ,in this case assignment is not possible
print(b)
#for assignment the list should be in same form
#in tuple we give lists also 
c=([1,2],[4,5],(3,6))
print(c)
c[1][1]=45
print(c)
#tuple is formed using () and it is immutable
a=(1,2,3,True,5+6j)
#a.index(3) ||gives index position
#a.count(3) ||gives how many times it is repeated
print(a)
print(type(a))
#only slicing is performed and remaining ooperatios cant be performed
print(list(a))
"""
#sets
"""
#no index, unordered,doesnt allow duplicates
r={3,67,54}
print(type(r))
print(r)
r.add(65)
print(r)
r.remove(3)
print(r)"""

#dictionaries: dict()
"""a={"name":"serena","id":76,"branch":"cse"}
print(a)
a["age"]=19
print(a)
a["id"]=13
print(a)
#delete: del my_dict[key]
#pop:key=dict.pop("key")"""
 #1.create list of 5 nos and print their sum
"""a=[5,4,3,2,1]
sum=0
for i in a:
    sum=sum+i
    print(sum)"""
#find smallest and largest no in the list
"""a=[1,10,100,-1,0]
min=a[0]
max=a[0]
for i in range(1,len(s)):
    if a[i]>max:
        max=a[i]
    if a[i]<min:
        min=a[i]
print(max,min)"""

#reverse a list without using the reverse() method


"""a=[4,3,6,2]
print(a[ : :-1]) """  

"""a=[4,3,6,2]
c=[]
for i in range(len(a)-1,-1,-1):
    c.append(a[i])
print(c)"""
#remove duplicates form a list
"""s=[1,2,3,3,4,5,1]
a=[]
for i in s:
    if i not in a:
        a.append(i)
print(a)"""
#count how many times each element appears in a list
"""s=[1,2,3,3,4,5,1]
a={}
for i in s:
    if i not in s:
        a[i]=1
    else:
        a[i]+=1
print(a)
  """
#find second largest in list
"""
s = [10, 20, 5, 50, 100]
largest = float('-inf')
second_largest = float('-inf')

for i in s:
    if i > largest:
        second_largest = largest
        largest = i
    elif i > second_largest and i != largest:
        second_largest = i

print("Largest:", largest)
print("Second largest:", second_largest)


s=[10,20,5,50,100]
largest=float('-inf')
second_largest=largest
for i in s:

    if i>largest:
        second_largest=largest
        largest=i
    elif i>second_largest and i!=largest:
        second_largest=i

print("Second largest:", second_largest)"""

#functions
"""def div(a,b):
    c=a/2
    print(c)
div(5,2)"""

#recursion
"""def fibanocci(n):
    if n==0 or n==1:
        return n
    return fibanocci(n-1)+fibanocci(n-2)
print(fibanocci(7))"""

#merge two lists and remove duplicates
"""a = {1, 2, 3, 4, 5}
b = {2, 10, 5, 11}
def merge(s, d):
    c = list(s) + list(d)
    res = []
    for i in c:
        if i not in res:
            res.append(i)
    return res
print(merge(a, b))"""

#check if list is palindrome or not
"""a = [1,4,2,4,1]
def pal(a):
    s = a[::-1]
    if a == s:
        print("palindrome")
    else:
        print("not palindrome")
pal(a)"""


#find common elements between two lists
"""s=[1,2,3,4]
a=[5,6,3,7]
def common(num1,num2):
    for i in range(len(num1)):
        for  in range(len(num2)):
            if num1[i]==num2[j]:
               print(num1[i])
common(s,a)"""
 #square every element in a list using a loop
"""s=[3,4,5,6]
for i in range(len(s)):
    s[i]=s[i]**2
print(s)
#
s = [3, 4, 5, 6]
def sq(s):
    c = [i*i for i in s] 
    print(c)
sq(s)"""

#get even and odd nos separate from list
"""s=[1,2,3,4,5,6,7,8,9]
e=[]
o=[]
def sep(nums):
    for i in nums:
        if i%2==0:
            e.append(i)
        else:
            o.append(i)
print("even:",e,"odd:",o)
sep(s)
#
s = [1, 2, 3, 4, 5, 6, 7, 8, 9]
e = []
o = []
def sep(nums):
    for i in nums:
        if i % 2 == 0:
            e.append(i)
        else:
            o.append(i)
sep(s)
print("even:", e, "odd:", o)"""
#replace negative nos with 0
"""s=[-9,4,5,-2,-6,3]
def replace(nums):
    for i in range(len(nums)):
        if nums[i]<0:
            nums[i]=0
            print(s)
        replace(s)     """

#LENGTH OF TUPLE 
"""s=(6,8,9,5)
def len(nums):
    count=0
    for i in s:
        count+=1
        print(count)
len(s)"""
#concatenate two tuples and print result
#find the maximum and minimum value in tuple
s=[1,2,3,4,5,6]
target=8
def exist(s)





