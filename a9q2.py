def chkGreater(A, B):
    if(A > B):
        return A
    elif(A == B):
        return A
    else:
        return B

def main():
    Value1 = int(input("Enter the First number"))
    Value2 = int(input("Enter the Second number"))
    Ans = 0
    
    Ans = chkGreater(Value1, Value2)
    
    if((Ans*2) == (Value1 + Value2)):
        print("Both the values are same", Ans)
    else:
        print("The Greater number is :", Ans)

if __name__ == "__main__":
    main()
