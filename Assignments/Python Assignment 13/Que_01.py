#Q1. Write a program which accepts length and width of rectangle and prints area.

def area(ip_length,ip_width):
    return ip_length*ip_width

def main():
    length=int(input("Enter length:"))
    width=int(input("Enter width:"))

    result=area(length,width)
    print(f"Area of length {length} & width {width} is:",result)


if __name__=="__main__":
    main()