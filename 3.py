import  word_5_frq

result=word_5_frq.top_5('textflile.txt')

print("top fove words")
for word,count in result:
    print(word,':',count)
