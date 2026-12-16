#!/usr/bin/env python3
number1 = int(input("Enter the first number: "))
number2  = int(input("Enter the second number: "))
result= number1*number2
print(result)
if result<0:
 print("the result is negative")
elif result>0:
 print("the result is positive")
else:
 print("The result is positive and negative.")
