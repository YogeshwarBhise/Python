def printCube(A):
    return A*A*A

def main():
    Value1 = int(input("Enter the number"))
    
    Ans = 0
    
    Ans = printCube(Value1)
        
    print("The Cube of entered number is :", Ans)

if __name__ == "__main__":
    main()
