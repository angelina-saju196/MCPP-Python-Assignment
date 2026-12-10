import mymath
while True:
    print("\n---MATH OPERATIONS---")
    print("1.Factorial")
    print("2.Check Prime Number")
    print("3.Reverse Number")
    print("4.Exit")

    choice=input("Enter your choice(1-4):")
    if choice == "1":
       n=int(input("Enter a number:"))
       print("Factorial:",mymath.factorial(n))
    elif choice == "2":
        n=int(input("Enter a number:"))
        if mymath.is_prime(n):
            print("It is a Prime Number")
        else:
            print("It is not a Prime Number")
    elif choice == "3":
        n=int(input("Enter a Number:"))
        print("Reversed Number:",mymath.reverse_number(n))
    elif choice == "4":
        print("Exiting program.Goodbye!")
        break
    else:
        print("Invalid choice! Please enter 1 to 4.")