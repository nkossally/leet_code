class Solution:
    def findNumberOfLIS(self, nums: list[int]) -> int:
        max_lens = []
        counts = []
        
        for i in range(len(nums)):
            j = i - 1
            max_len = 1
            count = 1
            for j in range(i):
                if nums[j] < nums[i]:
                    length = max_lens[j]
                    if length >= max_len:
                        max_len = length + 1
                        count = counts[j]
                    elif length == max_len - 1:
                        count += counts[j] 

            counts.append(count)
            max_lens.append(max_len)
        max_len = 0
        count = 0
        for i in range(len(nums)):
            length = max_lens[i]
            if length > max_len:
                max_len = length
                count = counts[i]
            elif length == max_len:
                count += counts[i]

        print("max lens", max_lens)
        print("counts", counts)
        return count
                
        