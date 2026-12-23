def chkEven(A):
    
    Data = list()

    #for i in range(2,A+1,1):
     #   if(i % 2 == 0):
     #       print(i)
     #       Data.append(i)

    for i in range(2,A+1,2):
        Data.append(i)

    return Data

no = 10
Ans = chkEven(no)
print(Ans)
