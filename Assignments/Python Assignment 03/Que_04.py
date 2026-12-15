#Write a fcuntion that does not rettuen anything  but  print a massage.
#explain default return value of such function.

def Display():
    print("Display function does not return anything.")

def main():
    Display()
    result = Display()
    print("The default return value of the function is:", result)

if __name__=="__main__":
    main()