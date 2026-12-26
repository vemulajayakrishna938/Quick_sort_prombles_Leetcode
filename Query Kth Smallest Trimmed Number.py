class Solution:
    def smallestTrimmedNumbers(self, nums, queries):
        answer = []
        for k, trim in queries:
            arr = []
            for i in range(len(nums)):
                trimmed = nums[i][-trim:]
                arr.append((trimmed, i))
            arr.sort()
            answer.append(arr[k-1][1])
        return answer
nums = ["102", "473", "251", "814"]
queries = [[1,1], [2,3], [4,2], [1,2]]
obj = Solution()
result = obj.smallestTrimmedNumbers(nums, queries)
print(result)