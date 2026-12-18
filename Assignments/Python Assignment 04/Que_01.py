# PYTHIN LIST AND TUPLE DIFFERNCE

def main():
    # Creating a list
    my_list = [10,20,"python",1.5,True]
    
    # Creating a tuple
    my_tuple = (10,20,"python",1.5,True)
    
    # Displaying the list and tuple
    print("List:", my_list)
    print("Tuple:", my_tuple)
    
    # Modifying the list
    my_list[0]=100
    print("Modified List:", my_list)

    #modifying the tuple will raise an error
    my_tuple[0]=100
    print("Modified Tuple:", my_tuple)  # TUPLE IS IMMUTABLE SO IT WILL RAISE AN ERROR
    


if __name__ == "__main__":
    main()