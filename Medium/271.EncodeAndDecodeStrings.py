#My solution: time complexity O(n)



class Solution:

    def encode(self, strs: list[str]) -> str:
        encoded_string = ""

        for string in strs:
            encoded_string += "§" + f"{len(string)}" + "§" + string 


        return encoded_string


    def decode(self, s: str) -> list[str]:
        decoded_strs = []
        i = 0

        if len(s) == 0:
            return []
        
        while i < len(s):
            if s[i] == "§":
                current_str = ""
                curr = i+1
                length = ""
                while s[curr] != "§":
                    length += s[curr]
                    curr += 1
                length = int(length)
                for j in range(curr+1, curr+1+length):
                    current_str += s[j]

                i = curr + 1 + length
                decoded_strs.append(current_str)

           
        return decoded_strs