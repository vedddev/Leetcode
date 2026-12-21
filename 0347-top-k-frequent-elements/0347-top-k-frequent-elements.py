class Solution(object):
    def topKFrequent(self, nums, k):
        mp={}
        for i in nums:
            if i in mp:
                mp[i]+=1
            else:
                mp[i]=1
        top_k = sorted(mp, key=mp.get, reverse=True)[:k]
        return top_k
        