def printSquare(A):
    return A*A

def main():
    Value1 = int(input("Enter the number"))
    
    Ans = 0
    
    Ans = printSquare(Value1)
        
    print("The Square of entered number is :", Ans)

if __name__ == "__main__":
    main()
