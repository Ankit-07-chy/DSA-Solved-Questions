class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        score = {}
        for char in chars:
            score[char] = 0

        for char in word:
            score[char] = score.get(char,0) + 1

        final_ans = 0
        for i in range(0, len(limits)):
            final_ans += min(limits[i], score[chars[i]])
        return final_ans


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna