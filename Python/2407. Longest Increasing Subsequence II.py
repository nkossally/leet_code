from copy import deepcopy
import heapq


class Solution(object):
    def lengthOfLIS_1(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        heap = []
        max_len = 0
        for num in nums:
            cpy = deepcopy(heap)
            curr_len = 1
            while cpy:
                neg_len, num_2 = heapq.heappop(cpy)
                if num_2 < num and num - num_2 <= k:
                    curr_len = -neg_len + 1
                    break
            heapq.heappush(heap, [-curr_len, num])
            max_len = max(max_len, curr_len)
        return max_len

    def lengthOfLISSlow(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        heap = []
        max_len = 0
        for num in nums:
            new_heap = []
            curr_len = 1
            while heap:
                neg_len, num_2 = heapq.heappop(heap)
                heapq.heappush(new_heap,  [neg_len, num_2])
                if num_2 < num and num - num_2 <= k:
                    curr_len = -neg_len + 1
                    break
            while heap:
                neg_len, num_2 = heapq.heappop(heap)
                if num_2 >= num:
                    break
                heapq.heappush(new_heap, [neg_len, num_2])

            heapq.heappush(new_heap, [-curr_len, num])
            heap = new_heap
            max_len = max(max_len, curr_len)
        return max_len