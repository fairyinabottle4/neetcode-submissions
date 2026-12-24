class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.endOfWord = True


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        trie = Trie()
        res = set()
        visited = set()

        def dfs(i, j, acc, node):
            if (i < 0 or j < 0 
                or i >= len(board) 
                or j >= len(board[0])
                or (i, j) in visited):
                return

            char = board[i][j]

            if char not in node.children:
                return

            node = node.children[char]
            acc = acc + char

            if node.endOfWord:
                res.add(acc)

            visited.add((i, j))

            dfs(i + 1, j, acc, node)
            dfs(i - 1, j, acc, node)
            dfs(i, j + 1, acc, node)
            dfs(i, j - 1, acc, node)

            visited.remove((i, j))

        for word in words:
            trie.insert(word)

        for i in range(len(board)):
            for j in range(len(board[0])):
                dfs(i, j, "", trie.root)

        return list(res)