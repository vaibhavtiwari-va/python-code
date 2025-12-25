# dic={
#     "Harry": "Human being",
#     "spoon": "object"
# }

# print(dic["spoon"])

# info={'name':'karan', 'age':19 , 'eligible': True}

# # print(info['name2'])
# print(info.get('name2'))


# print(info)
# print(info.keys())

# for keys in info.keys():
#     print(info[keys])

#     print(f"the corresponding value to the key {keys} is  {info[keys]}")

# print(info.items())
# for keys, values in info.items():
#     print(f"the corresponding value to the key {keys} is  {values}")
# while keys in info.keys():
#     print(info)    

# methods in dictionary

ep1 = {122: 45, 123: 89, 567: 69, 670: 69, "hello":67}
ep2 = {222: 67, 566: 90}

# ep1.pop(567)
# print(ep1)


ep1.update(ep2)
print(ep1)

ep1.clear()
print(ep1)



del ep1[122]
print(ep1)

del ep1["hello"]
print(ep1)