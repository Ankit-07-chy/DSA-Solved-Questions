class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        freq = {}
        for idx,val in enumerate(nums):
            freq[val] = idx
    
        for i in range(len(operations)):
            curr = operations[i][0]
            new = operations[i][1]

            ele_idx_arr = freq[curr]
            nums[ele_idx_arr] = new
            freq[new] = ele_idx_arr

            del freq[curr]

        return nums