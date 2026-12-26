class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmaps = {}
        for item in strs:
            dic = {}
            for character in item:
                if character in dic.keys():
                    dic[character] = dic[character]+1
                else:
                    dic[character] = 1
            if tuple(sorted(dic.items())) in hashmaps.keys():
                hashmaps[tuple(sorted(dic.items()))].append(item)  
            else:
                hashmaps[tuple(sorted(dic.items()))] = [item]
        output = []
        for item in hashmaps.values():
            output.append(item)
        return output