
class TrieNode:
    def __init__(self):
        self.children = {}
        self.frequency = 0
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word, frequency=1):
        word = word.lower().strip()

        if not word:
            return

        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

        node.is_end = True
        node.frequency += frequency

    def search_prefix(self, prefix):
        prefix = prefix.lower().strip()
        node = self.root

        for char in prefix:
            if char not in node.children:
                return []

            node = node.children[char]

        results = []

        def collect_words(current, current_word):
            if current.is_end:
                results.append({
                    "word": current_word,
                    "frequency": current.frequency
                })

            for char, child in current.children.items():
                collect_words(child, current_word + char)

        collect_words(node, prefix)

        return results
