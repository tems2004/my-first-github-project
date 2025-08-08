while True:
    try:
        num1=int(input("Enter the first number: "))
        num2=int(input("Enter the second number: "))
        num3=num1/num2
    except ZeroDivisionError:
        print("Error: Cannot divide by Zero! Please try again.")
    except ValueError:
        print("Error: Invalid input! Please enter numeric values.")
    except Exception as e:
        print(f"Unexpected error occurred: {e}")
    else:
        print(f"Result: {num3}")
        break
    finally:
        print("Program attempt finished.")