class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        ret = 0
        curr_min = prices[0]
        for price in prices:
            ret = max(ret, price - curr_min)
            curr_min = min(curr_min, price)
        return ret
