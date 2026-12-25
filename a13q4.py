#Q4. Write a program which accepts one number and prints binary equivalent.



def Binaryy(A):
    Val = A
    rem = 0
    ans = list()

    while(Val != 0):
        rem = Val % 2
        Val = Val // 2
        ans.append(rem)

    ans.reverse()
    return ans

def main():
    No = int(input("Enter the Number: "))

    Ans = Binaryy(No)

    print("Binary is :", Ans)

if __name__ == "__main__":
    main()