# in pyhton there are 2 types of fucntions
# User defined 
# In built - len, range, type, id

def Display():
    print("***Inside Display***")
    print("No arguments are passed , so no parameters we got here")

def Addition(No1, No2):
    Sum = 0
    print("***Inside Addition***")
    print("The values you entered in main fucntion are passed on as arugments there while calling this fucntion, here they are pararmeters : ", No1 ,No2)

    Sum = No1 + No2
    return Sum
    
def main():
    Value1 = (int(input("Enter First number :")))
    Value2 = (int(input("Enter Second number : ")))

    Ans = Addition(Value1, Value2)

    Display()

    

if __name__ == "__main__":
    main()
