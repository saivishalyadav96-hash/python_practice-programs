num=int(input("enter the input"))
if num%2==0:
    print("EVEN")
else:
    print("ODD")

a=10
b=20
c=30
if a>=b and a>=c:
    print("greatest number:",a)
elif b>=c and b>=a:
    print("greatest number:",b)
else:
    print("greatest number:",c)

num=int(input("enter the input"))

fact=1
for i in range(1,num+1):
    fact=fact*i
print("factorial:",fact)

num=int(input("enter the input"))

a=0
b=1
for i in range(num):
    print(a,end="")
    c=a+b
    a=b
    b=c

num=int(input("enter the input"))
num=int(input("enter the input"))

a,b=b,a
print("after swapping")
print("a=",a)
print("b=",b)

num=int(input("enter the input"))
for i in range(1,11):
    print(num,"x",i,"=",num*i)

num=int(input("enter the input"))
sum=0

while num>0:
    digit = num%10
    sum = sum+digit 
    num=num//10
    print("sum of digits:",sum)

num = int(input("Enter a number: "))
temp = num
rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

if temp == rev:
    print("Palindrome Number")
else:
    print("Not a Palindrome")

num = int(input("Enter a number: "))
rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

print("Reversed number:", rev)

num = int(input("Enter a number: "))

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("Not a Prime Number")
            break
    else:
        print("Prime Number")
else:
    print("Not a Prime Number")

