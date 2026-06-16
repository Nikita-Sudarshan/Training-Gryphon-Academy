f=open("test.txt","w")
f.write("hello world")
f.close()
print("file created")


f=open("test.txt")
constant =  f.read()
print(constant )
f.close()

f=open("test.text", "w")
f.write("\n new line added")
f.close()
print("data added")
print("\n Nikita", "\n Nancy", "\n venaa")

with open ("students.txt","w") as f:
    f.write("whahah -68\n")
    f.write("nyx -1\n")

    f.write("martin -10\n")


