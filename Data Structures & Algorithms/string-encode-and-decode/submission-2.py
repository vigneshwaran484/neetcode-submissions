class Solution:

    def encode(self, strs: list[str]) -> str:
        res = []
        for s in strs:
            res.append(f"{len(s)}#{s}")
        return "".join(res)

    def decode(self, s: str) -> list[str]:
        res = []
        i = 0

        while i < len(s):
            # Find where the delimiter '#' is
            j = i
            while s[j] != "#":
                j += 1

            # Extract the length of the next string
            length = int(s[i:j])

            # Extract the string itself
            start = j + 1
            end = start + length
            res.append(s[start:end])

            # Move pointer to the start of the next length prefix
            i = end

        return res