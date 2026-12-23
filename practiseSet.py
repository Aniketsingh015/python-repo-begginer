'''
name="Aniket"
age=32
height=5.11
is_student=True


a=int(input("Enter first number"))
b=int(input("Enter second number"))
print(a+b)

print("Heloo python")
print("My name is aniket")
print("I am learning pythomn")


num1=int(input("Enter number 1"))
num2 =int (input("Enter number 2"))

print(num1+num2)
print(num1-num2)
print(num1*num2)
print(num1%num2)
print(num1//num2)
print(num1**num2)


num=int(input("Enter a number"))
if(num%2==0):
    print("this number is even")
else:
    print("this number is ood")



num=int(input("Enter a number"))
if(num>0):
    print("this number is positive")
elif(num==0):
    print("Number is 0")
else:
    print("this number is negative")



#lrgest of numbers

num1=int(input("Enter a number"))
num2=int(input("Enter a number"))
num3=int(input("Enter a number"))

if(num1>num2 and num2>num3):
    print(num1,"this is largest")
elif(num2>num3 and num2>num1):
    print(num2,"this number is largest")
else:
    print(num3,"is largest")

#match case
first=int(input("enter a number"))
second=int(input("Enter a number"))

operation= (input("Enter a operation"))

match operation:
    case "+":
        print(first+second)
    case "-":
        print(first-second)
    case "*":
        print(first*second)
    case "%":
        print(first%second)
    case "_":
        print("undefined")


# take aloop 
c=int(input("enter a number"))
for i in range(1,11):
    print(c,"x", i,"=",c*i)

'''

