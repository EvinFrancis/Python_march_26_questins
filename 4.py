# 4. String & Datatypes
# Write a program to:
# • Count the number of vowels in a given stringA

vowles=['a','e','i','o','u']
count=0
str1=str(input("Enter a string :")).lower()
for i in str1:

    if i in vowles:
        count+=1
print("Numebr of vowels:",count)

