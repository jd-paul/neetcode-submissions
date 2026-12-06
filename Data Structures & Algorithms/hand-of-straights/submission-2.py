"""
Input: hand = [1,2,4,2,3,5,3,4], groupSize = 4

[1,2,4,2,3,5,3,4]
[1,2,3,4,2,3,4,5]
[1,2,3,4] and [2,3,4,5]
"""
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        hand.sort()
        preMap = dict()
        min_n, max_n = 10000000000, 0

        for i in hand:
            min_n = min(min_n, i)
            max_n = max(max_n, i)

            if i in preMap:
                preMap[i] += 1
            else:
                preMap[i] = 1

        ###
        
        accumulated = 0
        while accumulated < len(hand):
            for key, value in preMap.items():
                if value <= 0:
                    continue
                else:
                    while preMap[key] > 0:
                        for j in range(0, groupSize):
                            curr = key + j
                            if curr in preMap and preMap[curr] > 0:
                                preMap[curr] -= 1
                                accumulated += 1
                            
                            else:
                                return False
                
        return True