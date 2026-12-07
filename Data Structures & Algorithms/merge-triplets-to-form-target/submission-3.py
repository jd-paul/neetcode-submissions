class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        """
        triplets[i] = [ai, bi, ci]
        target = [x, y, z]

        You may apply the following operation on triplets:
        - Choose two different triplets triplets[i] and triplets[j]
        - Update triplets[j] to become [max(ai, aj), max(bi, bj), max(ci, cj)].
        """ 

        target_a, target_b, target_c = target[0], target[1], target[2]

        preMap = {}
        current_triplet = None

        for index, triple in enumerate(triplets):
            triple_a, triple_b, triple_c = triple[0], triple[1], triple[2]
            if triple_a > target_a or triple_b > target_b or triple_c > target_c:
                preMap[index] = False
            else:
                current_triplet = triple
                preMap[index] = True
        
        if current_triplet is None:
            return False

        for index, triple in enumerate(triplets):
            if not preMap[index]:
                continue

            triple_a, triple_b, triple_c = triple[0], triple[1], triple[2]
            if triple_a == target_a or triple_b == target_b or triple_c == target_c:
                current_triplet[0] = max(triple_a, current_triplet[0])
                current_triplet[1] = max(triple_b, current_triplet[1])
                current_triplet[2] = max(triple_c, current_triplet[2])
        
        return current_triplet == target