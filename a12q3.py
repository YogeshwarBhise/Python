#Q3. Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.

Add = lambda A,B : A + B
Div = lambda A,B : A / B
Sub = lambda A,B :  A - B
Mult = lambda A,B : A * B

def main():
    No1 = int(input("Enter First number: "))
    No2 = int(input("Enter Second number: "))

    Ans = 0 
    Ans = Add(No1, No2)
    print("Addition is : ", Ans)
    
    Ans = Sub(No1, No2)
    print("Sub is : ", Ans)
    
    Ans = Div(No1, No2)
    print("Div is : ", Ans)
    
    Ans = Mult(No1, No2)
    print("Mult is : ", Ans)

if __name__ == "__main__":
    main()