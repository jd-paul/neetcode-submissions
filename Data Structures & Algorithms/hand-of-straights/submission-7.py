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
        if len(hand) % groupSize != 0:
            return False

        for i in hand:
            if i in preMap:
                preMap[i] += 1
            else:
                preMap[i] = 1

        for key, value in preMap.items():
            if value <= 0:
                continue
            else:
                while preMap[key] > 0:
                    for j in range(0, groupSize):
                        curr = key + j
                        if curr in preMap and preMap[curr] > 0:
                            preMap[curr] -= 1
                        
                        else:
                            return False
                
        return True