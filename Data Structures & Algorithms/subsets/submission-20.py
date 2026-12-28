class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        l = []
        for i in range(0, pow(2,len(nums))):
            l.append([])
        for i in range(0, pow(2,len(nums))):
            for j in range(0, len(nums)):
                if (i // pow(2,j)) % 2 != 0:
                    l[i].append(nums[j])
        return l
        