#The id function return the address of the variable
#If the vaule is same , only one memory is allcoated to that value and the same address is shared
#But if the value is shared and is a list, then different address are granted

a = 10
b = 10
#the above will have same value and shared address space

a = [10]
b = [10]

#the above will have same value but diff address
