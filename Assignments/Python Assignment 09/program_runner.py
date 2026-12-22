import Assignmnet_function as af

def main():
    # Display jai ganesh on screen
    af.Display()

    # check greater tahn two values
    val1=int(input('Enter first number:'))
    val2=int(input("Enter secand number:"))

    result=af.ChkGreater(val1,val2)
    
    if result==True:
        print("Greater number is:",val1)
    else:
        print("Greater number is:",val2)

    # Find square of numbers
    result=af.SquareOfNumber(val1)
    print(f"Square if number {val1} is:",result)

    # Find cube of number
    result=af.CubeOfNumber(val1)
    print(f"cUbe of number {val1} is:",result)

    



if __name__ == "__main__":
    main()