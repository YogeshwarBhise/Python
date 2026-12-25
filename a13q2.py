#Q2. Write a program which accepts radius of circle and prints area of circle.

def Area(R, PI = 3.14):
    return PI*(R*R)

def main():
    Radius = int(input("Enter Radius :"))
    

    Ans = Area(Radius)
    print("Area of circle : ", Ans)

if __name__ =="__main__":
    main()