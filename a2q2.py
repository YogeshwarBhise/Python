a = 10
b = 10
print("Value without the []")
print(id(a))
print(id(b))

print("address of the same values without the [] is ", id(a)==id(b))

a = [10]
b = [10]
print(id(a))
print(id(b))

print("address of the same values with the [] is", id(a)==id(b))


