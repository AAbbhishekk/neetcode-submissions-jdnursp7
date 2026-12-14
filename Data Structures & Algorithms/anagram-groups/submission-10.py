class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict

        anagram_dic = defaultdict(list)
        for word in strs:
            temp=[0]*26
            for char in word:
                temp[ord(char)-ord('a')]+=1
            anagram_dic[tuple(temp)].append(word)


        return list(anagram_dic.values())        