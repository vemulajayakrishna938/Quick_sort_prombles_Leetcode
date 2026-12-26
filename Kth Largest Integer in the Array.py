class solution():
    def kthlargestNumber(self,nums,k):
        nums.sort(key=int,reverse=True)
        return nums[k-1]
nums=["3","6","7","10"]
k=4
obj=solution()
result=obj.kthlargestNumber(nums,k)
print(result)