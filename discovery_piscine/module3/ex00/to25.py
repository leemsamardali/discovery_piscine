#!/usr/bin/env python3
number= int(input("Enter a number less than"))
if number>25:
 print("error")
else:
 while number <= 25:
   print("Inside the loop, my variable is", number)
   number += 1
