# 6. Group Anagrams (List + String)
# Write a function that:
# • Takes a list of strings
# • Groups anagrams together
# Example:
# Input: ["eat", "tea", "tan", "ate", "nat", "bat"]
# Output:
# [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
# #


def group_word(words):
    result=[]

    for word in words:
        sorted_word= sorted(word)
        found =False
        for i in result:
            print(result)

            if sorted(i[0])==sorted_word :
                i.append(word)
                print(i)
                found=True
                break
        if not found:
            result.append([word])

    print(result)




words=["eat", "tea", "tan", "ate", "nat", "bat"]
group_word(words)
