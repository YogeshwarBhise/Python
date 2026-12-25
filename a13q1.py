#Q1. Write a program which accepts length and width of rectangle and prints area.

def Area(A,B):
    return A*B

def main():
    Length = int(input("Enter lenght :"))
    Width = int(input("Enter width :"))

    Ans = Area(Length,Width)
    print("Area of rectangle : ", Ans)

if __name__ =="__main__":
    main()