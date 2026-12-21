# variable number of argument in function

def Display(*no):
    print(no)
    print(type(no))
    print(len(no))



def main():
    Display(10,20.5,"pune",True)




if __name__=="__main__":
    main()