class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = ''
        for ch in s:
            if ch.isalnum():
                cleaned += ch.lower()
        return cleaned == cleaned[::-1]

class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set('aeiouAEIOU')
        lst = list(s)
        l, r = 0, len(lst) - 1

        while l < r:
            while l < r and lst[l] not in vowels:
                l += 1
            while l < r and lst[r] not in vowels:
                r -= 1
            if l < r:
                lst[l], lst[r] = lst[r], lst[l]
                l += 1
                r -= 1

        return ''.join(lst)

class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set('aeiouAEIOU')
        lst = list(s)
        l, r = 0, len(lst) - 1

        while l < r:
            while l < r and lst[l] not in vowels:
                l += 1
            while l < r and lst[r] not in vowels:
                r -= 1
            if l < r:
                lst[l], lst[r] = lst[r], lst[l]
                l += 1
                r -= 1

        return ''.join(lst)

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
    def reverseString(self, s: list[str]) -> None:
        left, right = 0, len(s) - 1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1

class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        for i, ch in enumerate(s):
            if freq[ch] == 1:
                return i

        return -1

class Solution:
    def validPalindrome(self, s: str) -> bool:
        def is_pal(l, r):
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True

        l, r = 0, len(s) - 1
        while l < r:
            if s[l] != s[r]:
                return is_pal(l + 1, r) or is_pal(l, r - 1)
            l += 1
            r -= 1
        return True