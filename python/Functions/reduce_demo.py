from functools import reduce

def check_even(no):
    return (no%2==0)

def increment(no):
    return no+1

def addition(a,b):
    return a+b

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