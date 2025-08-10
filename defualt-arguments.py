def student(subject,marks):
    print("Subject = ",subject)
    print("marks = ",marks)

student("maths",78)

print("\n---------------------------------\n")

def student(subject = 'Science',marks=50):
    print("Subject = ",subject)
    print("marks = ",marks)


student("maths")

print("\n---------------------------------\n")

def student(subject ,marks ,*friends):
    print("Subject = ",subject)
    print("marks = ",marks)
    print("friends = ",friends)

student('maths',65,"kamal","saman")

print("\n---------------------------------\n")

def student(subject ,marks ,**friends):
    print("Subject = ",subject)
    print("marks = ",marks)
    for key,value in friends.items():
        print(key, '=', value)

student('maths',65,kamal=69,saman=50)
