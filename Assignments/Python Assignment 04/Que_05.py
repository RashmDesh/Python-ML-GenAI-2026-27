# Python program to demonstrate that strings are immutable in Python

def main():
    S="PYTHON"
    print("Original String:", S)
    print(id(S))
    s=s+"3"
    print("Modified String:", S)
    print(id(S))  # STRING IS IMMUTABLE SO IT WILL RAISE AN ERROR


if __name__ == "__main__":
    main()
