#dictionary 
student={
    "name":"nixs",
    "age":20,
    "city": "pune"
}
print(student)
print(student["name"])
print(student["age"])

student["location"]= "kothrud"
print(student)
del student["age"]
print(student)

#student mark system 
marks={
    "rahul":85,
    "priya":98,
    "rohan":79
}
for name, mark in marks.items():
    if mark>80:
        print(f"{name} - pass with {mark}")
    else:
        print(f"{name}- Average")



#list
list1=[1,2,3]
list1[0]=100
print(list1)


#tuples
tuple =(1,2,3)
tuple[0]=100
print(tuple)


















