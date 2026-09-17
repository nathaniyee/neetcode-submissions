class Solution:
    def isPalindrome(self, s: str) -> bool:
        # pointer at the front
        # pointer at the end
        # check if these pointers are equal, if they are ever not equal, it is NOT a palindrome
        # moving logic: case insensitive and ignores all non-alphanumeric characters

        left = 0
        right = len(s) - 1

        while left < right:
            if not s[left].isalnum():
                left += 1
                continue
            if not s[right].isalnum():
                right -= 1
                continue

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True