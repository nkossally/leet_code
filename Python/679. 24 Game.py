class Solution(object):
    def judgePoint24(self, cards):
        """
        :type cards: List[int]
        :rtype: bool
        """
        def recur(nums):
            if len(nums) == 1:
                return abs(24 - nums[0]) < .0001

            for i in range(len(nums)):
                for j in range(i + 1, len(nums)):
                    a = nums[i]
                    b = nums[j]
                    cpy = nums[:i] + nums[i + 1: j] + nums[j + 1:]
                    if recur(cpy[:] + [a + b]) or recur(cpy[:] + [a - b]) or recur(cpy[:] + [b - a]) or recur(cpy[:] + [a * b]) or (b != 0 and recur(cpy[:] + [float(a) / b])) or (a != 0 and recur(cpy[:] + [float(b) / a])):
                        return True
            return False
        cards = [float(card) for card in cards]
        return recur(cards)

