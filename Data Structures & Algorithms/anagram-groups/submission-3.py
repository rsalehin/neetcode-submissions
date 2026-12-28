class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for word in strs:
            standard = "".join(sorted(word))

            if standard not in groups:
                groups[standard] = []

            groups[standard].append(word)

        return list(groups.values())