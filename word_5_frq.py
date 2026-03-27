def top_5(filename):
    frq={}

    with open(filename,'r') as file:
        text=file.read()
    text=text.lower()
    text=text.split()
    
    for word in text:
        if word in frq:
            frq[word]+=1
        else:
            frq[word]=1
    print(frq)
    sorte=sorted(frq.items(),key=lambda x:x[1],reverse=True)
    print(sorte)
    return(sorte[:5])


