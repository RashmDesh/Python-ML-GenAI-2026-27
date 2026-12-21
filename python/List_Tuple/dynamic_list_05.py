def summation(values):
    sum=0
    
    for x in values:
        sum=sum+x
    
    return sum



def main():
    data=[]

    size=int(input("Enter number of element:"))
  
    print("Please enter the elements:")
    for i in range(size):
        no=int(input())
        data.append(no)

    ans=summation(data)
    print("summation is :",ans)





if __name__=="__main__":
    main()
    