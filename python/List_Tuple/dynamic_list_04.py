def suumation(values):
    sum=0
    
    for x in values:
        sum=sum+x
    
    print("summnation is:",sum)



def main():
    data=[]

    size=int(input("Enter number of element:"))
  
    print("Please enter the elements:")
    for i in range(size):
        no=int(input())
        data.append(no)

    suumation(data)





if __name__=="__main__":
    main()
    