#  ___________________________________________1. print table of given by the user___________________________________________________
# a = int(input("Enter a Number"))

# for i in range(1,11):
#     print(f"{a} * {i} = {i*a}")


#  __________________________________2. IN LIST PRINT START WITH S______________________________________________________
# l = ["Sahi", "Soham", "Sachin", "Rahul"]

# for name in l:
#     if(name.startswith("S")):
#         print(f"Hello {name}")

# ____________________________________________ 3. attempt 1st problem with while loop ______________________________________

# a = int(input("Enter a number"))

# i=1
# while(i<=10):
#     print(f"{a} * {i} = {i*a}")
#     i +=1

# ____________________________________________ 4. write a program check given number is prime or not ______________________________________
# n = int(input("Enter a number: "))

# for i in range(2, n):
#     if(n%i) == 0:
#         print("Number is not prime")
#         break
# else:
#     print("Number is prime")


# ____________________________________________ 5. print sum of n natural number  ______________________________________

# n = int(input("Enter a number"))

# i= 1
# sum=0
# while(i<=n):
#     sum +=i
#     i +=1
# print(sum)


# ____________________________________________ 6. print factorial of given number using for loop ______________________________________

# n = int(input("Enter a number : "))

# prod = 1
# for i in range(1,n+1):
#     prod = i*prod

# print(f"the factorial of {n} is {prod}")

# ____________________________________________ 7.  ______________________________________
'''
  *
 ***
*****
'''

# n = int(input("Enter a NUmber : "))

# for i in range(1,n+1):
#     print(" "* (n-i), end="")
#     print("*"* (2*i-1), end="")
#     print("")


# ____________________________________________ 8.  ______________________________________

# n = int(input("Enter A number"))

# for i in range(1,n+1):
#     print("*"* (2*i-1), end="")
#     print("")

 
# ____________________________________________ 9.  ______________________________________
# n = int(input("Enter the number: "))
# for i in range(1, n+1): 
#     print("*"* i, end="")
#     print("")



# ____________________________________________ 10.  ______________________________________
'''

***
* *       for n = 3
***


'''
# n = int(input("Enter the number: "))
# for i in range(1, n+1): 
#     if(i==1 or i==n):
#         print("*"* n, end="")
#     else:
#         print("*", end="")
#         print(" "* (n-2), end="")
#         print("*", end="")
#     print("")


# ____________________________________________ 11. print table of given number in reverse order ______________________________________

n= int(input("ENter a number : "))

for i in range(1,11):
    print(f"{n} * {11-i} = {n*(11-i)}")