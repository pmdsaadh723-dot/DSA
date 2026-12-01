class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        count = {}
        for i, val in enumerate(s):
            count[val] = i
        left = 0
        curr = {s[0]: 0}
        res = []
        for right, val in enumerate(s):
            curr[val] = 0
            if count[val] == right:
                del curr[val]
                if not curr:
                    res.append(right-left+1)
                    left = right+1
        return res