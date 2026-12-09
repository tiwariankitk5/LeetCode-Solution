class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = {c: {c} for c in set(s + sub)}
        for old_c, new_c in mappings:
            allowed.setdefault(old_c, {old_c}).add(new_c)
            
        n, m = len(s), len(sub)
        for i in range(n - m + 1):
            if all(s[i + j] in allowed[sub[j]] for j in range(m)):
                return True
                
        return False