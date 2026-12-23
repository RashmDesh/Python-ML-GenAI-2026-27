#Q5. Write a program which accepts marks and displays grade.
#Condition: >= 75 → Distinction
#           >= 60 → First Class
#           >= 50 → Second Class
#           < 50 → Fail

def Grade(marks):

    if (marks >=75):
        print("Distinction")
    elif(marks>=60 and marks<75):
        print("First class")
    elif(marks>=50 and marks < 60):
        print("Secand class")
    else:
        print("Fail")


def main():
    ip_marks=int(input("Enter marks to check grads:"))

    Grade(ip_marks)

if __name__=="__main__":
    main()