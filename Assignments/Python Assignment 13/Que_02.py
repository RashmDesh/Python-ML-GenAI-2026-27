# Q2. Write a program which accepts radius of circle and prints area of circle.
# area of cirecle=pi*square of radius

def AreaOfCircle(radius):
    return 3.14*(radius*radius)

def main():
    ip_radius=int(input("Enter radius to find area of circle:"))
   
    result=AreaOfCircle(ip_radius)
    print(f"Area of circle for radius {ip_radius}  is:",result)


if __name__=="__main__":
    main()
