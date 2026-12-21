import marvallous_list



def main():
    data=[]

    size=int(input("Enter number of element:"))
  
    print("Please enter the elements:")
    for i in range(size):
        no=int(input())
        data.append(no)

    ans=marvallous_list.summation(data)
    print("summation is :",ans)





if __name__=="__main__":
    main()
    