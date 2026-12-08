class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        freq=[0] * 32
        low=0
        high=0
        OR=0
        result=float('inf')
        def update(num,freq,flag):
            for i in range(32):
                if num & (1 << i):
                    if flag==0:
                        freq[i] += 1
                    else:
                        freq[i]-=1

        while high<len(nums):
            OR |=nums[high]
            

            update(nums[high],freq,0)
            result=min(result,abs(k-OR))
            if OR>k:
                newor=OR
                while low<=high and newor>k:
                    update(nums[low],freq,1)
                    low+=1
                    newor = 0
                    for i in range(32):
                        if freq[i] > 0:
                            newor |= (1 << i)
                    if low <= high:
    
                        result = min(result, abs(k - newor))
                    if result==0:
                        return 0
                OR=newor
            elif OR==k:
                return 0
            high+=1
        return result