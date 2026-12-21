# variable number of argument in function

def Display(*no):
    print(no)
    print(type(no))
    print(len(no))



def main():
    Display(10,20,30,40)




if __name__=="__main__":
    main()