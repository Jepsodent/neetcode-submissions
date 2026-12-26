class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashS = {}
        
        for i in s: 
            qty = hashS.get(i, 0) + 1
            hashS[i] = qty
        
        for i in t: 
            qty = hashS.get(i)
            if not qty or qty < 0: 
                return False
            hashS[i] -= 1
        
        for keys, items in hashS.items(): 
            if items != 0: 
                return False

        print(hashS)

        return True