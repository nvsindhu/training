
"""
a=int(input("enter a value:"))
b=int(input("enter a value:"))
c=a+b
print(c)
"""

"""
a=int(input("enter a value:"))
b=int(input("enter a value:"))
c=a/b
print(c)
"""

"""
a=int(input("enter a value:"))
b=int(input("enter a value:"))
c=a//b
print(c)"""#integer division

"""
a=float(input("enter a value:"))
b=float(input("enter a value:"))
c=a/b
print(c)
"""
# system defined functions

#logical operators
"""
a=5
b=7
while a==6 or b==7:
    print("true")
    break
    """

#comparision operators

#assignment operators

"""
a=int(input("enter a value:"))
b=int(input("enter a value:"))
print(a+b)
print(a-b)
print(a/b)
print(a//b)#modulee
print(a*b)
print(a%b)  #remainder is output for this
"""#arithematic operators

"""
marks=int(input("enter value:"))
if marks >= 90 and marks<100:
    print("")
elif marks >= 80 and marks<100:
    print("grade:A")
elif marks >= 70 and marks<100:
    print("grade:B")
elif marks >= 40 and marks<100:
    print("pass")
elif marks < 40 and marks <100:
    print("fail")
else:
    print("invalid")
"""
#student grade

#swap 2 variables without using 3 rd one
# m1
"""
a=7
b=5
a,b=b,a
print(a)
print(b)
"""
#m2
"""""
a=6
b=4
print("before:",a,b)
a=a+b #10
b=a-b #6
a=a-b #4
print(a,b)
"""
#m3
"""""
a=6
b=7
a=a^b
b=a^b
a=a^b
print(a,b)
"""

#converting integer to binary
"""
a=20
bin_id=""
while a>0:
    r=a%2  #this is in integer
    bin_id=str(r)+bin_id
    a=a//2
print(bin_id)
"""

#binary to integer

"""binary_str = '1011'
decimal = 0

for i in range(len(binary_str)):
    digit = int(binary_str[-(i+1)])  # start from rightmost digit
    decimal += digit * (2 ** i)

print(decimal)  # Output: 11
"""

#print pattern using single for loop
"""
for i in range(6):
    print(i*"*")
    """
#pattern using for loops
"""for i in range(9):
    print(i*"*")"""
#single for loop
"""
for i in range(1,6):
    print((5-i)*" "+i*"*")"""
"""
for i in range(6):
    print(i*" ",(5-i)*"*")"""

"""
for i in range(6):
    print((5-i)*" "+i*"* ")"""

#for i in range(6):

for i in range(6):
    print(i*"*")
    print((5-i)*" "+i*"*")
