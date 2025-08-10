for x in range(1,6):
    print(x)


print("_________________________")

i =1 

while(i<6):
    print(i)
    i +=1


print("******************************continue****************************")


for x in range(1,6):
    if(x==3):
        continue  # x==3 nam skip karanna 
    print(x)


print("_________________________")

i =0 

while(i<6):
    i +=1
    if(i==3):
        continue
    print(i)
    
print("******************************Break****************************")


for x in range(1,6):
    if(x==3):
        break  # x==3 nam stop karanna 
    print(x)


print("_________________________")

i =0 

while(i<6):
    i +=1
    if(i==3):
        break
    print(i)
    