# Function with parameter and function without parameter demostartion


def function_with_parameter(nO1,nO2):
    print("Function with parameter")
    print("The value of nO1 is:", nO1)
    print("The value of nO2 is:", nO2)

def function_without_parameter():
    print("Function without parameter")


def main():
    function_with_parameter(10,20)
    function_without_parameter()    

if __name__=="__main__":
    main()