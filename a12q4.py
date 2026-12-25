'''
Q4. Write a program which accepts one number and prints that many numbers starting from 1.

Input: 5

Output: 1 2 3 4 5
'''

def PrintX(No):
    L1 = list()
    for i in range(1,No+1,1):
        L1.append(i)

    return L1
    
def main():
    No1 = int(input("Enter First number: "))
    
    Ans = list()
    
    Ans = PrintX(No1)

    #print(Ans)

    for i in range(len(Ans)):
        print(Ans[i])
    
    

if __name__ == "__main__":
    main()