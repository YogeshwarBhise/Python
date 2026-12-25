'''
Q1. Write a program which accepts one number and checks whether it is prime or not.

Input: 11

Output: Prime Number
'''


def ChkPrime(No):
    Prime = True

    for i in range(2,No):
        if(No % i == 0):
            Prime = False

    return Prime

def main():
    no = int(input("Enter number : "))

    Ans = ChkPrime(no)

    if(Ans == True):
        print("Prime")
    else:
        print("Not Prime")    


if __name__ == "__main__":
    main()


  