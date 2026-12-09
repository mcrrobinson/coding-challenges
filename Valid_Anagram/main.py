class Solution:
    # def isAnagram(self, s: str, t: str) -> bool:
    #     if sorted(s) == sorted(t):
    #         return True
    #     return False

    def isAnagram(self, s: str, t: str) -> bool:
        s_map = {}
        t_map = {}
        length_of_s = len(s)
        length_of_t = len(t)

        if length_of_s != length_of_t:
            return False

        for index in range(length_of_s):
            s_map[s[index]] = s_map.get(s[index], 1)
            t_map[t[index]] = t_map.get(t[index], 1)

        for key in s_map:
            if s_map[key] != t_map.get(key, 0):
                return False

        return True


print(Solution().isAnagram("yoghurt", "hurgoty"))
