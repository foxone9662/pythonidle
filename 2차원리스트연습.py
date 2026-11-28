rows=2
cols=4
odd=0
even=0

x=[[],[]]

for i in range(rows):
    for j in range(cols):
        a=int(input("입력:"))
        x[i].append(a)



for k in range(cols):
    odd+=x[0][k]
    even+=x[1][k]
    
    


print(x)
print(odd)
print(even)


         
