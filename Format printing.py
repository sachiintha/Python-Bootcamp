name = "kamal"
age = 22
score = 43.567

name,age,score = "kamal",22,43.567

# He is Kamal, He is 22 years old, and his score is 43.567

print("He is "+name+ ". He is "+str(age)+" years old, and his score is "+str(score))


print("He is %s. He is %d years old, and his score is %.2f" %(name, age, score))

print("He is {0}. He is {1} years old, and score is {2}" .format(name,age,score))

print(f"He is {name}. He is {age} years old, and his score is {score}")