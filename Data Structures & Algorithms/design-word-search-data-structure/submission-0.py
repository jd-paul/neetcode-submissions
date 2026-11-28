class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for ch in word:
            if ch in curr.children:
                curr = curr.children[ch]
            else:
                curr.children[ch] = TrieNode()
                curr = curr.children[ch]
                
        curr.endOfWord = True

    def search(self, word: str) -> bool:
        curr = self.root
        return self.dfs(0, word, curr)
    
    # Base cases.
    # 1. `.` means we can do anything
    # 2. we find a valid character.
    # 3. we don't find a valid character
    def dfs(self, index: int, word: str, curr: TrieNode) -> bool:
        if index == len(word):
            return curr.endOfWord
        elif word[index] == ".": # Iterate through all children
            lst = []
            for next_node in curr.children.values():
                lst.append(self.dfs(index+1, word, next_node))
            
            return any(lst)
        
        elif word[index] in curr.children:
            next_node = curr.children[word[index]]
            return self.dfs(index+1, word, next_node)
        else:
            return False