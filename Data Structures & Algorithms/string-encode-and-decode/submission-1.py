class Solution:

    def encode(self, strs: List[str]) -> str:
        ret = ""
        for string in strs:
            ret += str(len(string))
            ret += "#"
            ret += string
        return ret

    def decode(self, s: str) -> List[str]:
        i = 0
        ret = []
        while i < len(s):
            curr_len = ""
            while s[i] != "#":
                curr_len += s[i]
                i += 1
            i += 1
            curr_len = int(curr_len)
            ret.append(s[i: i + curr_len])
            i += curr_len
        return ret

        

        

