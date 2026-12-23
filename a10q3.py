def AllFacts(A):
    result = list()
    ans  = 0 
    for i in range(A,0,-1):
        result.append(i)

    print(result)
    return result    

def Factorails(A):
    size = len(A) 
    result = 1
    no = 1
    for i in range(1, size+1, 1):
        result = result * i
        
    return result   


def main():
    Value1 = int(input("Enter the number : "))
    
    Fact = list()
    Fact = AllFacts(Value1)

    ans = 0
    ans = Factorails(Fact)

    print("Factorails :",ans)

if __name__ == "__main__":
    main()
