def check_even(no):
    return (no%2==0)

def main():
    data=[1,2,3,4,5,6]

    print("Input data:",data)

 #   FData=filter(check_even,data)
    FData=list(filter(check_even,data))
    print("Data After filter:",FData)

    

if __name__ =="__main__":
    main()