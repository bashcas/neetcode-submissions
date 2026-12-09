class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        h = {}
        ans = []
        for s in strs:
            encoded = self.buildEncode(s)
            if encoded in h:
                ans[h[encoded]].append(s)
            else:
                h[encoded] = len(ans)
                ans.append([s])
        return ans
    def buildEncode(self, s):
        vocab = 'abcdefghijklmnopqrstuvwxyz'
        vocab_map = {v:i for i,v in enumerate(vocab)}
        encoded = [0] * len(vocab)
        for c in s: encoded[vocab_map[c]] += 1
        return tuple(encoded)


                    
