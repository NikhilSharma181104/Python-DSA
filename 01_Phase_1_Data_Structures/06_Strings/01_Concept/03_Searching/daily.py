class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
            
        s_sorted = sorted(s)
        t_sorted = sorted(t)
        
        l = 0
        while l < len(s_sorted):
            if s_sorted[l] != t_sorted[l]:
                return False
            l += 1
        return True

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        freq1 = [0]*26
        freq2 = [0]*26

        for ch in s1:
            freq1[ord(ch) - ord('a')] += 1

        for i in range(len(s1)):
            freq2[ord(s2[i]) - ord('a')] += 1

        if freq1 == freq2:
            return True

        for i in range(len(s1), len(s2)):
            freq2[ord(s2[i]) - ord('a')] += 1
            freq2[ord(s2[i - len(s1)]) - ord('a')] -= 1
            if freq1 == freq2:
                return True

        return False

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or not s:
            return ""

        need = Counter(t)
        have = {}
        formed = 0
        required = len(need)

        left = 0
        min_len = float('inf')
        min_start = 0

        for right in range(len(s)):
            ch = s[right]
            have[ch] = have.get(ch, 0) + 1

            if ch in need and have[ch] == need[ch]:
                formed += 1

            while formed == required:
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    min_start = left

                left_ch = s[left]
                have[left_ch] -= 1
                if left_ch in need and have[left_ch] < need[left_ch]:
                    formed -= 1
                left += 1

        return "" if min_len == float('inf') else s[min_start:min_start + min_len]