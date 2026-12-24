# Write a lambda function using filter() which accepts a list of strings and
#  returns a list of strings having length greater than 5.

def Greater_length(ip_string):
    if(len(ip_string)>=5):
        return ip_string

def main():
    val=int(input("Enter how many number you want to accept:"))
    ip_value=[]

    for i in range(val):
        str_value=input("Enter numbers:")
        ip_value.append(str_value)

    print(ip_value)

    result=list(filter(Greater_length,ip_value))
    print(f"All List element whos length is >=5:",result)

if __name__=="__main__":
    main()