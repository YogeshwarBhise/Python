def mulTable(A):
    
    result = list()
    no = 0
    for i in range(10):
        no = no + A
        result.append(no)
       
    return result   


def main():
    Value1 = int(input("Enter the number : "))
    
    ans = []
    ans = mulTable(Value1)

    print(ans)

if __name__ == "__main__":
    main()
