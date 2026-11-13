class Solution:

    def encode(self, strs: List[str]) -> str:
        size_list = []
        for string in strs:
            size_list.append(str(len(string)))
            size_list.append(",")
        size_string = "".join(size_list)
        appended_string = "".join(strs)
        return size_string + "#" + appended_string

        

    def decode(self, s: str) -> List[str]:
        sizes = []
        i = 0
        ret = []
        while s[i] != "#":
            curr = ""
            while s[i] != ",":
                curr += s[i] 
                i += 1
            sizes.append(int(curr))
            i += 1
        i += 1
        for size in sizes:
            ret.append(s[i: i + size])
            i += size
        return ret

        

