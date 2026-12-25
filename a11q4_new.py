'''
Q4. Write a program which accepts one number and prints reverse of that number.

Input: 123

Output: 321
'''

def revX(Num):
    revvv = list()
    Ans = 0
    while(Num != 0):
        Ans = Num % 10
        Num = Num // 10
        revvv.append(Ans)

    return revvv

def CreatInt(L1):
    size = len(L1)
    iRet = 0

    for i in range(size):
        iRet = (iRet*10) + L1[i]

    return iRet    

def main():
    Num = int(input("Enter the numbers : "))

    ans = revX(Num)

    ans = CreatInt(ans)
    print("The Sum of digits are :", ans)

if __name__ == "__main__":
    main()