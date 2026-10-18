class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            "{" : "}",
            "[" : "]",
            "(" : ")" 
        }
        stack = []

        for char in s: 
            if char in pairs: #kalo open bracket
                stack.append(char)

            elif not stack or pairs[stack.pop()] != char:
            #kalo close bracket + gak ada di stack jadi gaada pasangan
                return False
            
        return len(stack) == 0 #number of elements sama
            

            #pop remove element PALING TERAKHIR 
            #trus nyimpen datanya buat dicek

