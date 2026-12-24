from functools import reduce

check_even=lambda no : (no%2==0)

increment=lambda no : no+1

addition=lambda a,b : a+b

def main():
    data=[1,2,3,4,5,6]

    print("Input data:",data)

 #   FData=filter(check_even,data)
    FData=list(filter(check_even,data))
    print("Data After filter:",FData)

    MData=list(map(increment,FData))
    print("Data after map:",MData)

    Rdata=reduce( addition,MData)
    print("Data after reduce:",Rdata)


    

    

if __name__ =="__main__":
    main()