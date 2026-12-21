def summation(values):
    print("Values from summation functions",values)

def main():
    data=[]

    size=int(input("Enter number of elemet:"))
  
    print("Please enter the elements:")
    for i in range(size):
        no=int(input())
        data.append(no)

    summation(data)


if __name__=="__main__":
    main()
    