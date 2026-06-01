from Trie import Trie

moves = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]

class WordHuntBoard:
    def __init__(self, letters):
        
        # transform string into grid array
        self.board = [list(letters[i:i+4]) for i in range(0,16,4)]
        self.trie = Trie()
        self._load_dictionary()

    def _load_dictionary(self):
        with open("words_alpha.txt") as f:
            for word in f:
                word = word.strip().lower()
                if len(word) >= 3 and word.isalpha():
                    self.trie.insert(word)
    def solve(self):
        results = {}  # word -> first found path
        def dfs(r, c, path, visited, coords):
            if not self.trie.isPrefix(path):
                return
            if len(path) >= 3 and self.trie.search(path) and path not in results:
                results[path] = coords[:]
            for dr, dc in moves:
                nr, nc = r + dr, c + dc
                if 0 <= nr < 4 and 0 <= nc < 4 and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    dfs(nr, nc, path + self.board[nr][nc], visited, coords + [(nr, nc)])
                    visited.remove((nr, nc))
        for r in range(4):
            for c in range(4):
                dfs(r, c, self.board[r][c], {(r, c)}, [(r, c)])
        return sorted(results.items(), key=lambda x: (-len(x[0]), x[0]))