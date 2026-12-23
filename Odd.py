def ChkOdd(No):
    
    Data = list()

    for i in range(1,No+1, 2):
        Data.append(i)
        
    return Data


no = 10

Ans = ChkOdd(no)
print(Ans)
