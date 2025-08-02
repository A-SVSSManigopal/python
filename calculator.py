# calculator using conditional statements

a=int(input("enter the first number"))
b=int(input("enter the second number"))
print("options are\n addition=+\n subtraction=- \n multiplication=*\n Division=*\n modular division=%")
option=input("enter the option: ")

if option=='+':
    print("Addition=",a+b)   #prints Addition
elif option=='-':
    print("subtraction=",a-b)   #prints subtraction
elif option=='*':
    print("multiplication=",a*b)    #prints mutiplication
elif option=='/':
    print("Division=",a/b)  #prints Division
elif option=='%':
    print("Modular Division=",a%b)  #prints modulus
else:
    print("Enter the valid option") #if we enter other options