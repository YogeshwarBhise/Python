'''
Q3. Write a program which accepts one number and checks whether it is perfect number or not.

Input: 6

Output: Perfect Number
'''

def chkPrefect(A):
    Ans = list()

    for i in range(1,A,1):
        if(A % i == 0):
            Ans.append(i)

    size = len(Ans)
    Sum = 0 
    for i in range(size):
        Sum = Sum + Ans[i]
        #print(Sum)

    if (Sum == A):
        return True
    else:
        return False    
    

def main():
    no = int(input("Enter number :"))
    

    Ans = chkPrefect(no)
    if (Ans == True):
        print("Perfect number ")
    else:
        print("Not Perfect Number")

if __name__ =="__main__":
    main()