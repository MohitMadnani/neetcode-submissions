class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:

        res = []
        
        for start,end in queries:

            count = 0
            for i in range(start, end+1):
                if words[i][0] in "aeiou" and words[i][-1] in "aeiou":
                    count +=1

            res.append(count)


        return res

        