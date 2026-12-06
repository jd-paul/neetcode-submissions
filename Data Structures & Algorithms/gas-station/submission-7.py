# You must return the index of the station where the journey should start
# This index must be valid.
class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        self.gas = gas
        self.cost = cost
        self.memo = set()

        for i in range(0, len(gas)):
            if i not in self.memo:    
                if self.traverse(0, i, i):
                    return i
        
        return -1

    """
    gas[i] is the amount of gas at the ith station.

    cost[i] is the amount of gas needed to travel from the ith
    station to the (i + 1)th station.
    """
    def traverse(self, fuel: int, index: int, starting_index: int):
        traversed = []
        while fuel >= 0:
            fuel += self.gas[index]
            fuel -= self.cost[index]
            traversed.append(index)

            next_index = index + 1
            if next_index == len(self.gas):
                next_index = 0
            
            if next_index == starting_index and fuel >= 0:
                return True

            index = next_index

        for station in traversed:
            self.memo.add(station)

        return False