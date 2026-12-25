'''
Q3. Write a program which accepts one number and prints sum of digits.

Input: 123

Output: 6
'''

def sumX(Num):
    Sum = 0
    Ans = 0
    while(Num != 0):
        Ans = Num % 10
        Num = Num // 10
        Sum = Sum + Ans

    return Sum
def main():
    Num = int(input("Enter the numbers : "))

    ans = sumX(Num)

    print("The Sum of digits are :", ans)

if __name__ == "__main__":
    main()