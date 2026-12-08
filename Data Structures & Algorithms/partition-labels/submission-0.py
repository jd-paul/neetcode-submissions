class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        """
        You are given a string s consisting of lowercase english letters.

        We want to split the string into as many substrings as possible, while ensuring that each letter appears in at most one substring.

        Return a list of integers representing the size of these substrings in the order they appear in the string.
        """

        res = []
        preMap = {}
        for i, ch in enumerate(s):
            preMap[ch] = i # last index for that character

        # Iterate
        i = 0
        ch = s[i]
        max_index = preMap[ch]
        while i < len(s):
            ch = s[i]
            max_index = preMap[ch]
            counter = 1
            while i < max_index:
                i += 1
                ch = s[i]
                max_index = max(max_index, preMap[ch])
                counter+=1
            res.append(counter)
            i+= 1

        return res