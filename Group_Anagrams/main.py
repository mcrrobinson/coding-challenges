class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:

        for index in range(len(strs)):
            print(sorted(strs[index]))

        return strs

    # TODO: TO BE CONTINUED


print(Solution().groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
