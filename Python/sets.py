s={2,2,3,4,5,3,6}
print(s)

info={"carlo",False,5.9,19}
print(info)
harry={}
print(type(harry))

if "carlo" in info:
    print("yes, it is present")

else:
    print("no it is not")

harry=set()
print(type(harry))

# methods in sets
s1={1,3,5,6}
s2={3,4,7}


print(s1.union(s2))
print(s1.discard(s2))
print(s1.isdisjoint(s2))
print(s1.intersection(s2))
print(s2,s1.remove(3))
print(s2.pop())
print(s1.clear())