def addition(no1,no2):
    result=None
    result=no1+no2
    return result



def main():
    ans=addition(10,11)   # positional arg
    print(ans)

    
    ans=addition(10.2,11.5)   # positional arg
    print(ans)

    
    ans=addition("Jay","Ganesh")   # positional arg
    print(ans)


if __name__=="__main__":
    main()