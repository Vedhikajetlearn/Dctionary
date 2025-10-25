student={
    "name":"Vedhika",
    "age":12,
    "marks":[19.5,5,9.6],
    "addr":{
        "school":"abc",
        "home":"xyz"
        
    }
    
}
del student["age"]
del student["addr"]["home"]
student["marks"].append(5)
print(student)
student["addr"]["park"]="Disney park"
print(student["addr"])

for i in student:
    print(i,student[i])
    
for i in student.keys():
    print(i)
    
for i in student.values():
    print(i)