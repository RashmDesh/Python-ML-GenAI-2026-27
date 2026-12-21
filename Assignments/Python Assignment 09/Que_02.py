# WAP which contains one fucntion ChkGreater() that acdept two numbe and print greater number
def ChkGreater(no1,no2):
    if no1>no2:
        return True 
    else:
        return False
        

def main():
    val1=int(input('Enter first number:'))
    val2=int(input("Enter secand number:"))

    result=ChkGreater(val1,val2)

    if result==True:
        print("Greater number is:",val1)
    else:
        print("Greater number is:",val2)

if __name__=="__main__":
    main()