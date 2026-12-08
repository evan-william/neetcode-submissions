class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_s = []

        # cleaning
        for huruf in s:
            if huruf.isalnum():
                clean_s.append(huruf.lower())

        first_pointer = 0
        second_pointer = len(clean_s) - 1 # 18

        # wasitacaroracatisaw
        while len(clean_s) > 1: # wasitacaroracatisaw
            if clean_s[first_pointer] == clean_s[second_pointer]: 
                clean_s.pop(second_pointer)
                clean_s.pop(first_pointer)

                first_pointer = 0
                second_pointer = len(clean_s) - 1
                
            else:
                return False

        return True