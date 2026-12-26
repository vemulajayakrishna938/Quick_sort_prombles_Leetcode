class Solution:
    def findKthLargest(self, nums, k):
        nums.sort(reverse=True)
        return nums[k - 1]
nums=[4, 5, 1, 2, 6, 3]
k=3
object=Solution()
result=object.findKthLargest(nums,k)
print(result)