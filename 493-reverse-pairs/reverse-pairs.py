class Solution:
    def reversePairs(self, nums: list[int]) -> int:
        
        def merge_sort(nums):
            n = len(nums)

            if n<= 1:
                return nums,0
            left,lp = merge_sort(nums[0:n//2])
            right,rp = merge_sort(nums[n//2:])

            j = 0
            count = 0

            for x in left:
                while j < len(right) and x > 2 * right[j]:
                    j += 1

                count += j
            
            
            l,r =0,0
            for i in range(n):
                if r==len(right) or (l < len(left) and left[l] <= right[r]):
                    nums[i] = left[l]
                    l += 1
                else:
                    nums[i] = right[r]
                    r += 1
            return nums,lp+rp+count
        
        nums,res = merge_sort(nums)
        return res


