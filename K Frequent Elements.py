class Solution():
    def topfrequent(self,nums,k):
        freq={}
        for num in nums:
            freq[num]=freq.get(num,0)+1
        arr=sorted(freq,key=freq.get,reverse=True)
        return arr[:k]
nums=[1, 1, 1, 2, 2, 3]
k=2
obj=Solution()
result=obj.topfrequent(nums,k)
print(result)