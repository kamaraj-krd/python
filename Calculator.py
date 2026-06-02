while True :
    print("What you want to do ?")
    print("1 Addition")
    print("2 Subtraction")
    print("3 Multiplication")
    print("4 Division")
    print("Do You Want to Quit?: Q/q")

    choice=input("Enter Your Choice: ")
    if choice=="Q" or choice=="q":
        break

    num1=float(input("Enter Number 1: "))
    num2 =float(input('Enter Number 2: '))

    if choice=="1":
        print(f"Result = {num1+num2}\n")
    elif choice=="2":
        print(f"Result = {num1-num2}\n")
    elif choice=="3":
        print(f"Result = {num1*num2}\n")
    elif choice=="4":
        if num2==0.0:
            print("Divide by Zero Error \n")
        print(f"Result = {num1/num2}\n")
    else:
        print("Invalid Choice")
    



