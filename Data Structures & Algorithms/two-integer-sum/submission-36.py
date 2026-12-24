class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapa = {}
        for index, num in enumerate(nums):
            search = target - num
            if search in mapa:
                return[mapa[search], index]
            mapa[num] = index