from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Instant stop
        if len(s) != len(t):
            return False
            
        # Counter creates a dictionary of character frequencies
        # If the dictionaries are identical, they are anagrams!
        return Counter(s) == Counter(t)