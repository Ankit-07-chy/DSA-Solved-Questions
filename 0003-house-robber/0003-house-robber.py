class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)

        @cache
        def fnx(idx):
            if idx > n-1:
                return 0

            pick = fnx(idx+2) + nums[idx]
            not_pick = fnx(idx+1)

            return max(pick,not_pick)
        
        return fnx(0)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna