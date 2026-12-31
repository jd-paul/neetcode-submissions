class Solution:
    def validPalindrome(self, s: str) -> bool:
        l, r = 0, len(s)-1
        not_yet_used = True

        def recurse(L, R) -> bool:
            while L <= R:
                CH_L, CH_R = s[L], s[R]
                if CH_L == CH_R:
                    L += 1
                    R -= 1
                else:
                    return False
            
            return True

        while l < r:
            ch_l, ch_r = s[l], s[r]

            if ch_l == ch_r:
                l += 1
                r -= 1
            else:
                if not_yet_used:
                    not_yet_used = False
                    return recurse(l, r-1) or recurse(l+1, r)
        
        return True

    