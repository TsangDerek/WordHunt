class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isEndofWord = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        curr = self.root
        for c in word:
            index = ord(c) - ord('a')
            if curr.children[index] is None:
                curr.children[index] = TrieNode()
            curr = curr.children[index]
        curr.isEndofWord = True

    def search(self, word):
        curr = self.root
        for c in word:
            index = ord(c) - ord('a')
            if curr.children[index] is None:
                return False
            curr = curr.children[index]

        return curr.isEndofWord
    
    def isPrefix(self, prefix):
        curr = self.root
        for c in prefix:
            index = ord(c) - ord('a')
            if index < 0 or index >= 26:
                return False
            if curr.children[index] is None:
                return False
            curr = curr.children[index]

        return True