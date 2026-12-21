def summition():
    pass

def main():
    data=[]

    size=int(input("Enter number of elemet:"))
  
    print("Please enter the elements:")
    for i in range(size):
        no=int(input())
        data.append(no)

    print("User Entered Data:",data)


if __name__=="__main__":
    main()
    