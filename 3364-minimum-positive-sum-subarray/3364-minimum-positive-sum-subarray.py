class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        result = float("inf")
        temp = l
        size = len(nums)
        while temp <= r:
            for i in range(size):
                if len(nums[i: i + temp]) >= l and len(nums[i: i + temp]) <= r:
                    current = sum(nums[i: i + temp])
                    if current > 0:
                        result = min(result, current)
                    else:
                        continue
            temp += 1
        if result == float("inf"):
            return -1
        return result