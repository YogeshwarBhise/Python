#Needs work
import ast as a
import sys as s

def DT(VL):
    val = type(VL)
    print(val)

def Addressss(VL):
    val = id(VL)
    print("Address is ", val)

def sizeee(VL):
    val = s.getsizeof(VL)
    print(val)


def main():
    print("Enter the value , whose details you would like to check")
    value = input()

    try:
        value = a.literal_eval(value)
    except:
        value = value

    DT(value)
    Addressss(value)
    sizeee(value)

if __name__ == "__main__":
    main()
