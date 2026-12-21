
def main():
    data=[]

    size=int(input("Enter number of elemet:"))
  
    print("Please enter the elements:")
    for i in range(size):
        no=int(input())
        data.append(no)

    sum=0

    for x in data:
        sum=sum+x

    print("summnation is:",sum)






if __name__=="__main__":
    main()
    