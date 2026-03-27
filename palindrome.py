str1="malayalam"
str2=""
for i in range(len(str1)-1,-1,-1):
    print(i)
    str2+=str1[i]
print(str2)
if str2==str1:
    print("palindrome")
else:
    print("not palindrome")


str3=str1[::-1]
str4="".join(reversed(str1))
print(str3,str4)
