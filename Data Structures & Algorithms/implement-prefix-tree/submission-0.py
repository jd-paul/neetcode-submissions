class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class PrefixTree:
    """
    A prefix tree used to efficiently store and retrieve keys in a dataset of strings.

    At each node, we have 0-26 possible characters.
    """
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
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
        for ch in word:
            if ch in curr.children:
                curr = curr.children[ch]
            else:
                return False
        return curr.endOfWord

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        counter = len(prefix)
        for ch in prefix:
            if ch in curr.children:
                curr = curr.children[ch]
                counter -= 1
            else:
                return False
        
        return counter <= 0