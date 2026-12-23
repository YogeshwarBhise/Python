chkEven = lambda No : (No % 2 != 0)

def getEven(A):
    Data = list()
    
    for i in range(1,A+1,1):
        Data.append(i)
    
    print(Data)
    
    size = len(Data)
    Final = list()
    Ans = False
    print(size)

    for i in range(0,size,1):
        Ans = chkEven(Data[i])
        if(Ans == True):
            Final.append(Data[i])
        
    return Final    

def main():
    No = int(input("Enter the number: "))
    
    Ans = getEven(No)

    print("Even numbers :", Ans)

if __name__=="__main__":
    main()
