# frist get prime numner

prime=[]
for i in range(2,51): 
    for j in range(2,i):
        if i%j==0:
            print(i,"not")
            break
    else:
        prime.append(i)

print(prime)

row=5
k=2*row
index=0
for i in range(row):
   for space in range(k):
       print(end=" ")
   k-=1
   for j in range(0,i+1):
      print(prime[index],end='')
      index+=1 
      if j<i:
        print(" "*2,end="")
   print()

   
   
   