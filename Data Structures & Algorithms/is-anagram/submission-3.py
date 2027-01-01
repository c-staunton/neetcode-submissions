class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        ordered_s = sorted(list(s))
        ordered_t = sorted(list(t))

        if ordered_s == ordered_t:
            return True

        return False