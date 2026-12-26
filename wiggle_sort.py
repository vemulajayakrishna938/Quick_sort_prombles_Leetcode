class solution():
    def wiggleSort(self,nums):
        arr=sorted(nums)
        n=len(nums)

        mid=(n+1)//2
        small=arr[:mid][::-1]
        large=arr[mid:][::-1]

        nums[::2]=small
        nums[1::2]=large
nums = [4, 5, 1, 2, 6, 3]
obj=solution()
obj.wiggleSort(nums)
print(nums)