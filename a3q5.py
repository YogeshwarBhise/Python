#what is the differene between print and return
#Explain with the example

def Examplee():
    Value = 11
    return Value

def main():
    print("Print is used to print the value directly on the standard console and is kind of static not stored Eg :")
    print("Yogeshwar")
    
    iRet = Examplee()
    print("Value from the return fucntion stored in a variable can be used later",iRet)

if __name__ == "__main__":
    main()
