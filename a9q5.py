Val1 = lambda A : (A % 3 == 0)
Val2 = lambda A : (A % 5 == 0)

def divisiblee(A):
    divbythree = Val1(A)
    divbyfive = Val2(A) 
    
    #print(divbythree)
    #print(divbyfive)

    if(divbythree == True and divbyfive == True):
        return True
    else:
        return False
    
def main():
    Value1 = int(input("Enter the number"))
    
    Ans = False
    
    Ans = divisiblee(Value1)
    if(Ans == True):
        #print(Ans)
        print("The entered number is divisble by 3 and 5 :", Value1)
    else:
        print("The entered number is not divisible by 3 and 5 :", Value1)


if __name__ == "__main__":
    main()
