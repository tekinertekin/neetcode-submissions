class Solution:
    def __init__(self):
        self.ret = []
        self.nums = None
    
    def helper(self, sub_list):
        s = sum(sub_list)
        if s == self.target:
            self.ret.append(sub_list[:])
            return
        elif s > self.target:
            return
        for item in self.nums:
            if not sub_list or sub_list[-1] <= item:
                sub_list.append(item)
                self.helper(sub_list)
                sub_list.pop()


    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        self.nums = nums
        self.target = target
        self.helper([])
        return self.ret
        