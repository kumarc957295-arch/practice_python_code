class Demo:
    a = 4           # this is class attribute
 
o = Demo()          # create an object
print(o.a)          # print the class attribute becuase instance attribute is not set
o.a = 0             #instance attribute is set
print(o.a)          # print the instance attribute becuase instance attribute is set
print(Demo.a)       #print class attribute
