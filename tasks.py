fruits=["apple","banana", "mango", "orange", "grapes"]
print(fruits[0])
print(fruits[1])
print(fruits[2])
fruits.append("pineapple")
del fruits[1]
print(fruits)

#task2
tuple=("Rahul", 20, "pune", "python")
print(tuple)

#tasks 3 
set=["rahul", "priya","rahul","rohan","priya","sneha"]
print(set)
set.append("Amit")
del set[3]
print(set)

#task4 
marks={
    "rahul":85,
    "Priya":90,
    "rohan":65
}
for name, mark in marks.items():
    if mark>75:
        print(f"{name} - pass with {mark}")
    else:
        print(f"{name}- fail with {mark}")
