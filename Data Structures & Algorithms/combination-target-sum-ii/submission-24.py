class Solution:
    def __init__(self):
        self.ret = []
        self.nums = None
    
    def helper(self, sub_list, index_list, used):
        s = sum(sub_list)
        if s == self.target:
            self.ret.append(sub_list[:])
            return
        elif s > self.target:
            return
        for idx in range(used, len(self.nums)):
            item = self.nums[idx]
            if idx - used > 0 and self.nums[idx - 1] == item:
                continue
            if not index_list or index_list[-1] < idx:
                sub_list.append(item)
                index_list.append(idx)
                self.helper(sub_list, index_list, idx + 1)
                sub_list.pop()
                index_list.pop()
    
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        self.nums = candidates
        self.nums.sort()
        self.target = target
        self.helper([], [], 0)
        return self.ret
        