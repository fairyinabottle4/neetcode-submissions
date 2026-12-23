class TrieNode:
    def __init__(self):
        self.endOfWord = False
        self.children = {}

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.endOfWord = True
        
    def search(self, word: str) -> bool:

        def helper(index, curr):

            if index == len(word):
                return curr.endOfWord
            
            c = word[index]

            if c == '.':
                for child in curr.children.values():
                    if helper(index + 1, child):
                        return True
                return False
            else:
                if c not in curr.children:
                    return False
                return helper(index + 1, curr.children[c])
        return helper(0, self.root)

        
