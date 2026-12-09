from collections import deque


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        num_map = {}
        ret = deque([0]*k, maxlen=k)
        for num in nums:
            num_map[num] = 1 + num_map.get(num, 0)
            for index in range(len(ret)):
                if num_map[num] > ret[index]:
                    if index == k - 1:
                        ret[index] = num
                    else:
                        continue

                else:
                    if index == 0:
                        break

                    else:
                        ret[index - 1] = num
        return list(ret)
        # if the value is larger than previous keep going
        # up until it is no longer larger, then shift
        # lists before down and dequeue the last.


print(Solution().topKFrequent([1, 1, 1, 3, 3, 2, 2, 2, 2], 3))
