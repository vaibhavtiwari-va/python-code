# MAP
def cube(X):
    return X*X*X
# print(cube(int(input())))
print(cube(2))

l=[1,2,3,4,5]
newl=[]

# # for item in l:
# #     newl.append(cube(item))
# # print(newl)

newl=list(map(cube,l))
print(newl)

newl= list (map(lambda x: x*x*x,l))
print(newl)

# FILTER

def filter_function(a):
    return a>2

newnewl=list(filter(filter_function,l))
print(newnewl)

from functools import reduce

numbers=[3,4,5,6,78,1]

def mysum(x,y):
    return x+y

sum= reduce(mysum,numbers)
print(sum)


#  is vs '=='
a = None
b = None

print(a is b) # exact location of object in memory
print(a is None) # exact location of object in memory
print(a == b) # value
