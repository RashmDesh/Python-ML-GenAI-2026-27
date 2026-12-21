# keyword argumnet function call

def Display(Name,Marks,Age):
    print("Student name:",Name)
    print("Student marks",Marks)
    print("Student age:",Age)



def main():
    Display(Age=34,Name="Rahul",Marks=78.90)
   # Display(Name="pooja",Age=ge=32,90.82)  NOT ALLOWED


if __name__ =="__main__":
    main()