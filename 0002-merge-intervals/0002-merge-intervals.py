class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key = lambda x : x[0])
        # print(intervals)

        result = []
        last_time = -1
        for interval in intervals:
            t2 = interval[1]
            t1 = interval[0]

            if t1 > last_time:
                result.append([t1,t2])
                
            else:
                last_interval = result.pop() 
                result.append([last_interval[0], max(t2,last_interval[1])])
            last_time = result[-1][-1]
        return result


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna