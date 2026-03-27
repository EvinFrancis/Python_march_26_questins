# 1. Array / List Problem
# Write a function to find all pairs in a list that sum to a target value.
# • Input: nums = [2, 4, 3, 5, 7, 8, 9], target = 7
# • Output: [(2,5), (4,3)]
# • Avoid duplicate pairs.


def target_pair(list1):
    pair_list=[]
    for i in range(len(list1)):
        for j in range(i+1,len(list1)):
            # print(i,list1[j])
            if list1[i]+list1[j]==7 :
                pair_list.append([list1[i],list1[j]])
                print(pair_list)





num1=[2,4,3,5,7,8,9,3]

target_pair(num1)