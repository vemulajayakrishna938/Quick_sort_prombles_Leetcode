class Solution:
    def countElements(self, nums, k):
        count = 0
        for i in range(len(nums)):
            greater = 0
            for j in range(len(nums)):
                if nums[j] > nums[i]:
                    greater += 1
            if greater >= k:
                count += 1
        return count
nums = [3, 1, 2]
k = 1
obj = Solution()
result = obj.countElements(nums, k)
print(result)