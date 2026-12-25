'''
Q1. Write a program which accepts one character and checks whether it is vowel or consonant.

Input: a

Output: Vowel 
'''
def chkAlpha(A):
    if(A == 'a'or A == 'e' or A == 'i' or A == 'o' or A == 'u'):
        return True
    elif(A == 'A'or A == 'E' or A == 'I' or A == 'O' or A == 'U'):
        return True
    else:
        return False

def main():
    Charr = str(input("Enter alphabbet"))

    Ans = chkAlpha(Charr)
    if(Ans == True):
        print("This is a vowel")
    else:
        print("This is a consonant")    

if __name__ == "__main__":
    main()