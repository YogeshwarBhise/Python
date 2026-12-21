# in pyhton there are 2 types of fucntions
# User defined 
# In built - len, range, type, id


def Addition(No1, No2):
    Sum = 0
    Sum = No1 + No2
    return Sum
    
def main():
    Value1 = (int(input("Enter First number :")))
    Value2 = (int(input("Enter Second number : ")))

    Ans = Addition(Value1, Value2)
    print("Addition is :", Ans)



if __name__ == "__main__":
    main()
