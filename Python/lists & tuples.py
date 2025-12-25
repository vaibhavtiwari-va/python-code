# l=[3,4,5,"harry",True]
# print(l)
# # print(type(l))
# # print(l[0])
# # print(l[1])
# # print(l[3])
# # print(l[4])

# print(l[-3])
# print(l[len(l)-3])
# print(l[5-3])
# print(l[2])

# print(l[:])

# lst= [i*i for i in range(10)]
# print(lst)

# lst= [i*i for i in range(10) if i%2==0]
# print(lst)


# lst=[11,56,89,1,2,3,4,5,6]
# lst.append(7)
# print(lst)

# lst.sort()
# print(lst)

# lst.sort(reverse=True)
# print(lst)

# print(lst.index(11))

# m=lst
# m[0]=0
# print(lst)

# m=lst.copy()
# m[0]=0
# print(lst)

# m=lst.insert(0,70)
# print(lst)

# n=[100,200,300]
# n.extend(lst)
# print(n)

# n=[100,200,300]
# k=n+lst
# print(k)


# # TUPLES
# tup=[1,2,4,5,7,8]
# # tup[0] !=90
# # tup[0] =90
# print(type(tup), tup)
# print(tup[0])
# print(tup[1])
# print(tup[2])
# print(tup[3])
# print(tup[-1])
# print(tup[-2])

# if tup[0]==90:
#     print("yes")
# else:
#     print("no")

# if 8 in tup:
#         print("yes it have number" ,tup[5])
# else:
#         print("no it doesnt have this number")

# tup=tup[0:4] 
# print(tup)      

# operation on tuples 
tuple=(0,1,2,3,2,311,1,3,2,3,3)
res=tuple.count(3)
print(res)
res= tuple.index(3)
print(res)
res =tuple.index(311)
print(res)
res = tuple.index(3,4,8)
res= len(tuple)
print("Count of 3 is:" ,res)