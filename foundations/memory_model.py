a=[1,2]
b=a
print(id(a), id(b))

b.append(3)
print(a)


# value vs refrence

a=[1,2]
b=a
c=[1,2]

print("a === c:", a == c) #
print("a is b:", a is b) # True
print("a is c:", a is c) # False

# Mutable vs Immutable

#Mutable 

x = 10
y = x
x += 1

print("x:", x) # 11
print("y:", y) # 10

# Immutable

x = [1, 2, 3]
y = x
x.append(4)

print("x:", x) # [1, 2, 3, 4]
print("y:", y) # [1, 2, 3, 4]

# ID Experiment

m = 10
n = 10
print("small int same id", id(a) == id(b))

x = 1000
y = 1000 
print("larget int same id", id(x) == id(y))

