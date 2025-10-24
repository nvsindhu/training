"""
#type casting
a=5.986
print(int(a))

b=5
print(float(b))

c=7
print(str(c))
print(round(a,2))

v="hell"
print(v)    

a="1011"
print(int(a,2))

a=5
print(id(a))
a=7
print(id(a))
"""

#print nos from 1 to 10 using a loop
"""
for i in range(1,11):
    print(i)
"""
"""
i=1
while i<=10:
    print(i)
    i+=1
    """
"""
for i in range(2,21,2):
        print(i)"""

#EVEN FROM 1 TO 20 USING WHILE
"""
i=1
while i<=20:
      if i%2==0:
        print(i)
    i+=1
"""

"""
# sum of 1 to 100 
i=1
sum=0
while i<=100:
        sum=sum+i
        i+=1
print(sum)

#product of nos from 1 to 10
pro=1
for i in range(1,11):
     pro=pro*i 
print(pro)  

#count the no of digits in given no
s=1234
count=0
while s>0:
       rem=s%10
       count+=1
       s=s//10
print(count)

#to calculate sum of digits in a no
s=1234
sum=0
while s>0:
       rem=s%10
       sum=sum+rem
       s=s//10
print(sum)

#reverse of given no using loop
s=1312
ran=0
while s>0:
       rem=s%10
       ran=ran*10+rem
       s=s//10
print(ran)
"""
"""
#print  all nos b/w 1 to 100 divisible by 5
for i in range(1,100):
    if i%5==0:
        print(i)
#
i=1
while i<=100:
    if i%5==0:
        print(i)
    i+=1

#factorial of a no using a for loop
n=int(input("enter a no:"))
fact=1
for i in range(1,n+1):
    fact=fact*i
print(fact)    
"""


#count how many evenand odd digits in a no
"""
n=int(input("enter:"))
even=0
odd=0
while n>0:
    rem=n%10
    if rem%2==0:
            even+=1
    else:
            odd+=1
    n=n//10
print("even count:",even)
print("odd count:",odd)
"""
#largest digit in a no
"""
n=int(input())
largest=0
while n>0:
       rem=n%10
    if (largest>rem):
       largest=rem
    n=n//10
print(largest)

#smallest digit in a no
n=int(input("enter:"))
min=9
while n>0:
       r=n%10
    if (r<n):
       min=r
    n=n//10
print(min)
       """
#calculate the power of no without using ** operator
"""
power=3
n=int(input("enter value:"))
res=1
for i in range(power):
    res=res*n
print(res)

#
#check if a number is palindrome or not
n=67876
rev=n
tem=0
while n>0:
    r=n%10
    tem=tem*10+r
    n=n//10
if (rev==tem):
    print("palindrome")
else:
    print("not palindrome")
    """
#find each character in a string
"""
a="dileep"
print(a[0:])
a="dileep"
print(a[0:3])
#print each character of a string
s="pragati college"
for i in s:
    print(i)
"""
#count vowels and consonants in a string
"""
s="nvdileep"
vowel_count=0
consonant_count=0
v=['a','e','i','o','u']
for i in range(len(s)):
    if s[i] in v:
        vowel_count+=1
    else:
        consonant_count+=1
print("vowels:",vowel_count,"consonants:",consonant_count)
"""

#reverse a string using for loop
"""
s="nvs"
for i in range(len(s)-1,-1,-1):
    print(s[i],end="")
s="nvs"
for i in range(len(s)-1,-1,-1):
    print(s[i])

#count upper and lower case letters in a string
s="StuDyInG"
lowercase=0
uppercase=0
for i in range(len(s)):
    bin=ord(s[i])
    if bin>=65 and bin<=90:
        uppercase+=1
    elif bin>=97 and bin<=122:
        lowercase+=1
print("lowercase:",lowercase,"uppercase:",uppercase)
#check if a string is a palindrome
s="malayalam"
i=0
j=len(s)-1
while i<j:
    if s[i]!=s[j]:
        print("not palindrom")
        break
    i+=1
    j-=1
    print("palindrome")
    break

#print only vowels present in the string
s = "sravan"
vowels = "aeiouAEIOU"
for char in s:
    if char in vowels:
        print(s)
        break
#find the no of spaces, digits,special char in a string
s="it& 8& ilgk"
sc,dc,spc=0,0,0
for char in s:
    if char==" ":
        sc+=1
    elif 48<=ord(char)>=57:
        dc+=1
    elif 32<=ord(char)>=47:
        spc+=1
print(sc,dc,spc)

#print every second character of a string using a loop
s="bhargavi"
for i in range(2,len(s),2):
    print(s[i])
    """

#using loops print *'s
for i in range(5):
    for j in range(n+i):
        print("*",end="")
    print()
#
n=5
for i in range(n):
    for j in range(n-i):
        print("*",end="")
        print()

for i in range(n):
    for j in range(n-i):
        print("",end="")
    for j in range((2*i-1)):
        print("*",end="")
        print()