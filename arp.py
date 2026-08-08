'''s="Hai"
i=len(s)-1
p=""
while i>=0:
    p=p+s[i]
    i=i-1
print(p)'''
p=int(input("Enter the limit"))
for i in range(2,p+1):
    for j in range(2,p+1):
        if i%j==0:
            break
    print(i)
        
    
    

