class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        max_words = 0
        for i in range(len(sentences)):
            words = sentences[i].split()
            if len(words)> max_words:
                max_words = len(words)
        return max_words