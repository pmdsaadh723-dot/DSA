class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = [0] * 26
        min_deletions = 0
        for ch in s:
            index = ord(ch) - ord('a')
            freq[index] += 1
        dis_chars = 0
        for count in freq:
            if count != 0:
                dis_chars += 1
        freq.sort()
        del_need= dis_chars - k
        if del_need < 0:
            return 0
        for i in range(26):
            if freq[i] != 0:
                if del_need == 0:
                    break
                min_deletions += freq[i]
                del_need -= 1
        return min_deletions