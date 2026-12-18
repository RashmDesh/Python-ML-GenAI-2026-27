# dict in python 
# DICTIONARY IS A COLLECTION OF KEY-VALUE PAIRS. IT IS MUTABLE AND UNORDERED.

def main():
    my_dict = {"name": "Rashmi", "age": 30, "city": "Pune"}
    print("Original Dictionary:", my_dict)
    
    # Modifying the dictionary
    my_dict["age"] = 31
    print("Modified Dictionary:", my_dict)

if __name__ == "__main__":
    main()