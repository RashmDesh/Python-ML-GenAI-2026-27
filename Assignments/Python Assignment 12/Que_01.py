# Q1. Write a program which accepts one character and checks whether it is vowel or consonant.

def check_vowel_consonant(no):
    vowels=["a","e","i","o","u"]

    for v in vowels:
        if(no==v):
            return True
            break 
        else:
            return False
            break




def main():
    value= input("Enter character only, To check its vowels nor not:")

    result=check_vowel_consonant(value)
    
    if(result==True):
        print(f"Given character {value} is vowels")
             
    else:
        print(f"Given character {value} is consonant")


if __name__=="__main__":
    main()
    


