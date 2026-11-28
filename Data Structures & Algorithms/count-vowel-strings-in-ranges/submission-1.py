class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        n = len(words)
        res = []
        prefix = [0]  * (n+1)
        
        for i in range(1,n+1):
            w = words[i-1]
            is_vowel = 1 if w[0] in "aeiou" and w[-1] in "aeiou" else 0
            prefix[i] = prefix[i-1] + is_vowel


        for start,end in queries:
            amt = prefix[end+1] - prefix[start]
            res.append(amt)


        return res

        