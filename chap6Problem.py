# ___________1. in four number print greater int. number.

# a = int(input("Enter Integer Number: "))
# b = int(input("Enter Integer Number: "))
# c = int(input("Enter Integer Number: "))
# d = int(input("Enter Integer Number: "))

# if(a>b and a>c and a>d):
#     print("This is Greater",a)
    
# elif(b>a and b>c and b>d):
#     print("This is Greater",b)

# elif(c>b and c>c and c>d):
#     print("This is Greater",c)

# else:
#     print(d,"This is Greater")

# ______________2. Make Program in 3 sub. each sub. 33 minimum marks is required and overall 40% is required

# marks1 = int(input("Enter Marks 1: "))
# marks2 = int(input("Enter Marks 2: "))
# marks3 = int(input("Enter Marks 3: "))

# # Check for total percentage
# total_percentage = (100*(marks1 + marks2 + marks3))/300

# if(total_percentage>=40 and marks1>=33 and marks2>=33 and marks3>=33):
#     print("You are passed:", total_percentage)

# else:
#     print("You failed, try again next year::: you got: ", total_percentage , "PERCENTAGE")

# print("REASON: you're  fail in one or more subject")


# ___________________3. SPAM COMMENT

# p1 = "Make a lot of money"
# p2 = "buy now"  
# p3 = "subscribe this"  
# p4 = "click this"

# message = input("Enter your comment: ")

# if((p1 in message) or (p2 in message )or (p3 in message) or (p4 in message)):
#     print("This comment is a spam")

# else:
#     print("This comment is not a spam")


# ___________________4. check string length is 10 or greater lor nlolt
# username = input("Enter username: ")

# if(len(username)<10):
#     print("Your username contains less than 10 characters")
# else:
#     print("All IS WELL")


# ____________________5. find your name in the list or not
# l = ["Badal", "Rohan", "Shubham", "Divya"]

# name = input("Enter your name: ")

# if(name in l):
#     print("Your name is in the list")
# else:
#     print("Your name is not in the list")


#  __________________________ 6. write a program and check the grade A/B/C or ?
# marks = int(input("Enter your marks: "))

# if(marks<=100 and marks>=90):
#     grade = "Ex"
# elif(marks<90 and marks>=80):
#     grade = "A"
# elif(marks<80 and marks>=70):
#     grade = "B"
# elif(marks<70 and marks>=60):
#     grade = "C"
# elif(marks<60 and marks>=50):
#     grade = "D"
# elif(marks<50):
#     grade = "F"

# print("Your grade is:", grade)


#  ___________________ 7. check messages are talking about Badal
post = input("Enter the post: ")



if("Badal".lower() in post.lower()):
    print("This post is talking about Badal")

else:
    print("This post is not talking about Badal")