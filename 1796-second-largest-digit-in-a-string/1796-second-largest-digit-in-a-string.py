class Solution:
    def secondHighest(self, s: str) -> int:

        # fxn will check either character is digit or not?
        def checkDigit(char):
            if char in "1234567890":
                return True
            return False

        first_highest = -1
        second_highest = -2

        for char in s:
            if checkDigit(char):
                if int(char) > first_highest:
                    second_highest = first_highest
                    first_highest = int(char)

                if first_highest > int(char) > second_highest:
                    second_highest = int(char)

        return second_highest if second_highest != -2 else -1
