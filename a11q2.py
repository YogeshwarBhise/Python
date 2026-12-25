'''
Q2. Write a program which accepts one number and prints count of digits in that number.

Input: 7521

Output: 4
'''

def CountX(Num):
    iCnt = 0
    Ans = 0
    while(Num != 0):
        Num = Num // 10
        iCnt = iCnt + 1
    return iCnt
def main():
    Num = int(input("Enter the numbers : "))

    ans = CountX(Num)

    print("The number of digits are :", ans)

if __name__ == "__main__":
    main()