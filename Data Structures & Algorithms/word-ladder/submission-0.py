class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList: 
            return 0
        
        adjList = collections.defaultdict(list)

        # beginWord is not initially in the wordList, but beginWord will also be part of the graph. So we need to add this to wordList
        wordList.append(beginWord)

        # we form the adjacency list. the nodes are essentially words that have each alphabet replaced with a '*', and the initial value is only the word itself
        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + "*" + word[j + 1:]
                adjList[pattern].append(word)
        print(adjList)

        visited = set([beginWord])
        queue = deque([beginWord])
        # starts at 1 because we are counting the nodes not the edges
        res = 1

        while queue:
            # this for loop segments the queue into layers. Quite a typical approach
            for i in range(len(queue)):
                word = queue.popleft()
                if word == endWord:
                    return res
                # again we reconstruct the same pattern from earlier for each popped word. We check the neighbors, which are full complete words. 
                for j in range(len(word)):
                    pattern = word[:j] + "*" + word[j + 1 :]
                    for neiWord in adjList[pattern]:
                        if neiWord not in visited:
                            visited.add(neiWord)
                            queue.append(neiWord)
            res += 1 #increment after the entire layer
        return 0




