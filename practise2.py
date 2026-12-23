# # i=int (input("Enter a number"))

# # if(i<0):
# #     print("number is negative")
# # elif(i==0):
# #     print("Number is 0")
# # else:
# #     print("Number is positive")

# # print ("end")



# # age=int(input("Enter you age"))

# # if(age<18):
# #     print("not able to vote")
# # else:
# #     print("yes vote")


# # i=int(input("enter a number"))

# # if(i%2==0):
# #     print("Number is even")
# # else:
# #     print("Number is odd")


# # match case statement
# '''
# 1. 
# 2. 
# Ask the user to enter a day number (1–7) and print the corresponding day of
# the week using 
# match case .
# Write a program using 
# 1. 
# match case that simulates a simple calculator.
# Ask the user for two numbers and an operation (+, -, *, /).
# 2. 
# Perform the operation using 
# match case 
# '''

# i=int(input("Enter a number"))
# match i:
#     case 1:
#         print("Monday")
#     case 2:
#         print("TuesDay")
#     case 3:
#         print("Wedday")
#     case 4:
#         print("Thrusday")
#     case 5:
#         print("Friday")
#     case 6:
#         print("Saturday")


# a=int(input("enter first number:"))
# b=int (input("Enter second number:"))

# operation=input("choose an operation")

# match operation:
#     case '+':
#         print(a+b)
#     case '-':
#         print(a-b)
#     case '*':
#         print(a*b)
#     case '%':
#         print(a%b)


'''
3. For Loops 
2.
Print numbers from 1 to 10 using a 
for loop.
'''
for i in range(1,11):
    print(i)

'''
Print the multiplication table of a number (entered by user).
'''
num=int (input("Enter a number"))
for i in range(1,11):
    print(num, "x", i, "=", num*i)
    


'''
4. 
Calculate the sum of all numbers from 1 to 100 using a 
Print the following pattern using a 
*
**
***
****

'''

for i in range (1,5):
    
     print('*'*i)