# is the string in pangram
str1="The quick brown fox jumps over the lazy dog" 
str2='abcdefghijklmnopqrstuvwxyz'

str3=''

for s in str1:
    if s.isalpha():
        if s.lower() in str2 and s.lower() not in str3:
            str3+=s.lower()

print(len(str3))
if len(str3)==26:
    print("pannagram")
else:
    print("niot apanagram str")