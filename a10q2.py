def sumNatural(A):
    
    result = 0
    no = 1
    for i in range(1, A+1, 1):
        result = result + no
        no = no +1

    return result   


def main():
    Value1 = int(input("Enter the number : "))
    
    ans = 0
    ans = sumNatural(Value1)

    print("Sum of natural numbers :",ans)

if __name__ == "__main__":
    main()
