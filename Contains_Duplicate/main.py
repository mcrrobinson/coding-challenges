class Solution:
    """ Convert list to set is o(n) time
        Create set is o(n) space
    """

    def containsDuplicate(self, nums: list[int]) -> bool:
        return len(nums) != len(set(nums))


print(Solution().containsDuplicate([1, 2, 3, 1]))
