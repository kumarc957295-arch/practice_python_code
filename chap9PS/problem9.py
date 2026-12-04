# 9. Write a program to find out whether a file is identical and matches the content of another file.

with open("file1", "r") as f:
    content1 = file1.read()

with open("file2", "r") as f:
    content2 = file2.read()

if(content1 == content2):
    print("same content")
else:
    print("not same content")
