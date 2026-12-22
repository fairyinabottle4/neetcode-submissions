
# You need to create your own TrieNode! With properties children and endOfWord. We don't even store the current character!
class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        # notice how each method follows the same pattern. You initialise cur to be the root, then iterate through the given string, updating cur to the character in the children dict. 
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        # set to true as at this point, cur would be at the last character
        cur.endOfWord = True

    def search(self, word: str) -> bool:
        cur = self.root
        for c in word:
            if c not in cur.children:
                return False
            cur = cur.children[c]
        # search method searches for an entire word, therefore the endOfWord value will tell you if it is a whole word or not. 
        return cur.endOfWord
        
    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for c in prefix:
            if c not in cur.children:
                return False

            cur = cur.children[c]
        # only difference with search is that it does not need to be a whole word
        return True
        
        