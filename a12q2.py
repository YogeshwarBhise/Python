'''
Q2. Write a program which accepts one number and prints its factors.

Input: 12

Output: 1 2 3 4 6 12
'''
def Facts(A):
    Factor_list = list()

    for i in range(1,A+1,1):
        if(A%i == 0):
            Factor_list.append(i)

    return Factor_list        

def main():
    n = int(input("Enter number: "))
    Ans = list()

    Ans = Facts(n)

    print("Factors are : ", Ans)


if __name__ == "__main__":
    main()