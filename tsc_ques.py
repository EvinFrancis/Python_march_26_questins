def graetest(arr):
    count_zrero=0
    count_neg=[]
    product=1
    
    
    if len(arr)==1:
        return arr[0]
    for i in arr:
        if i ==0:
            count_zrero+=1
            pass
        elif i<0:
            count_neg.append(i)
        else:
            product*=i
    count_neg.sort()
    if len(count_neg)%2==0:
        
        for num in count_neg:
            print(num)
            product*=num
    else:
        count_neg.pop()
        for num in count_neg:
            print(num)

            product*=num
    if product==1 and count_zrero>0 and len(count_neg)==0:
        return 0
    return product

nums= [-1, -2, -3, 4, 3]

print(graetest(nums))
