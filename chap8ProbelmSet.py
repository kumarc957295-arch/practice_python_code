#  ______________________________ 1. Write a program using functions to find greatest of three number

# a= int(input("Enter a number : "))
# b= int(input("Enter a number : "))
# c= int(input("Enter a number : "))

# def greatest():
#     if(a>b and a>c):
#         print(f"{a} is greater value")
#     elif(b>a and b>c):
#         print(f"{b} is greater value")
#     if(c>b and c>a):
#         print(f"{c} is greater value")

# greatest()

####### print(greatest(a, b, c))


#  ____________________________ 2. write a program using function to convert celcius to fehrenheit

# c= int(input("Enter temp. in celcius : "))


# def converation():
#     fehrenheit = (c * 9/5) + 32
#     print(fehrenheit)

# converation()

#  ________________________________________3. how do you prevent a python print() function to print a new line at the end
# print("a")
# print("b")
# print("c", end="")
# print("d", end="")



# __________________________________________4. write a recursive function to calculate the sum of first n natural number


'''
sum(1) = 1
sum(2) = 1 + 2
sum(3) = 1 + 2 + 3
sum(4) = 1 + 2 + 3 + 4
sum(5) = 1 + 2 + 3 + 4 + 5

sum(n) = 1 + 2 + 3 + 4.... n -1 + n
sum(n) = sum(n-1) + n
'''

# def sum(n):
#     if(n==1):
#         return 1
#     return sum(n-1) + n

# print(sum(5))


# __________________________________________5. using functions print this pattern
'''
print 
***
**
*
'''
# def pattern(n):
#     if(n==0):
#         return  # totally khatam
#     print("*" * n)
#     pattern(n-1)


# pattern(3)


# __________________________________________6. using function print inch to cms

# def inch_to_cms(inch):
#     return inch * 2.54

# n= int(input("Enter a number : "))
# print(f"the value of {n} inch in cms = {inch_to_cms(n)}")


# __________________________________________7. write a pyhton function to remove a given word from a list and strip it at the same time


def rem(l, word):
    n = [] 
    for item in l:
        if not(item == word):
            n.append(item.strip(word))
    return n


l = ["Harry", "Rohan", "Shubham", "an"]

print(rem(l, "an"))



# _________________________________________8. print multiplication of given number using functions

# def multiply(n):
#     for i in range(1, 11):
#         print(f"{n} * {i} = {n*i}")

# multiply(5)