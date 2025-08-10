name = 'Apple Orange'

# stratswith()
#   endswith()

print(name.startswith("A"))
print(name.startswith("r"))
print(name.startswith("App"))
print(name.startswith("Ora"))

print(name.startswith("Ora",6))

print(name.endswith("e"))
print(name.endswith("n"))

#Replce function

print("\n Replace Function \n")

x = "kamal, 22, colombo"

print(x)

print(x.replace(",","-"))

print(x.replace("l","h"))

#Join function

print("\n Join Function \n")

x = 'abc'
y = 'xyz'

print(x.join(y))

print(" ".join(y))


name2 = ['kamal', 'saman', 'nimal']

print("-".join(name2))



#Split function

print("\n Split Function \n")

name3 = "nimal, kamal, saman"

print(name3.split(" "))

print(name3.split())

print(name3.split("a"))


name4 = "nimal, kamal, saman\n 45 65 22"
print(name4.split())
print(name4.split("\n"))
print(name4.splitlines())
