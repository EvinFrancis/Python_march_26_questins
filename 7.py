# Write a function that:
# • Compresses a string using counts of repeated characters
# Example:
# Input: "aaabbc"
# Output: "a3b2c1"

str1=input("enter a string:")
str2=set(str1)

for i in str2  :
    count1=0
    count1=str1.count(i)
    print(f"{i}{count1}", end="")
