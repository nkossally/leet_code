from copy import deepcopy
import heapq

# Iterative Segment Tree
class SegmentTree:
    def __init__(self, n, fn):
        self.n = n
        self.fn = fn
        self.tree = [0] * (2 * n)
       
    def query(self, l, r):
        l += self.n
        r += self.n
        res = 0
        while l < r:
            if l & 1:
                res = self.fn(res, self.tree[l])
                l += 1
            if r & 1:
                r -= 1
                res = self.fn(res, self.tree[r])
            l >>= 1
            r >>= 1
        return res
    
    def update(self, i, val):
        i += self.n
        self.tree[i] = val
        while i > 1:
            i >>= 1
            self.tree[i] = self.fn(self.tree[i * 2], self.tree[i * 2 + 1])
class Solution:
    # Inspired from the solution of Bakerston
    # Basically we make an array to store nums in increasing order and find what is the size of the LIS ending there
	# Our array is 0 to max element from the given nums
    # We need to find the elements smaller than n till the limit k which are in nums before this num
    # so simply all the elements previous to our current num are smaller(till k smaller)
    # now how to find LIS's size?
    # Since we are updating elements left to right in our array we know the LIS's size of elements smaller
    # than our current num
    # we just need to find the largest LIS size in range (num - k, num) from our array
    # This is a range query and can be efficiently answered using Segment Trees.
    def lengthOfLIS(self, nums, k):
        n = max(nums)
        res = 1
        tree = SegmentTree(n, max)
        for num in nums:
            num -= 1
            mm = tree.query(max(0, num - k), num)
            tree.update(num, mm + 1)
            res = max(res, mm + 1)
        return res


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