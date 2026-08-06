class Solution:
    def isPalindrome(self, s: str) -> bool:
        #filter
        f_str = ''.join([x for x in s if x.isalnum()]).lower()

        i = 0
        j = len(f_str) - 1
        while i < j:
            if f_str[i] != f_str[j]:
                return False

            i += 1
            j -= 1

        return True


sol = Solution()
print(sol.isPalindrome(s="No lemon, no melon"))