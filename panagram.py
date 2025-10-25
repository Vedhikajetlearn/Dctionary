import string

list=[]
sentence=input("Please enter").lower()
for i in sentence:
    # if i in string.ascii_lowercase:
    if i.isalpha():
        if i not in list:
            list.append(i)
        
print (list)
        
alphabet={
    
}
for i in string.ascii_lowercase:
    alphabet[i]=0
print(alphabet)    
for i in sentence:
    if i in string.ascii_lowercase:
        alphabet[i]+=1
print(alphabet)