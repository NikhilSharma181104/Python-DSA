# ============================================================
# Word Ladder  (LeetCode 127 - Hard)
# ============================================================
# Transform beginWord → endWord, changing one letter at a time.
# Each intermediate word must be in wordList.
# Return the number of words in the shortest transformation,
# or 0 if impossible.
#
# beginWord="hit", endWord="cog",
# wordList=["hot","dot","dog","lot","log","cog"]
#
# hit → hot → dot → dog → cog  =  5 words
#
# Model as unweighted graph: edge between words differing by 1 char.
# BFS gives shortest path (fewest transformations).
#
# Optimisation: for each position, try all 26 letters
# instead of comparing against all words → O(26 * L * N) vs O(N²*L)
#
# Time: O(N * L * 26)  N=words, L=word length
# Space: O(N * L)
# ============================================================

from collections import deque
from typing import List


def ladder_length(beginWord: str, endWord: str, wordList: List[str]) -> int:
    word_set = set(wordList)
    if endWord not in word_set:
        return 0

    queue   = deque([(beginWord, 1)])   # (word, steps)
    visited = {beginWord}

    while queue:
        word, steps = queue.popleft()

        for i in range(len(word)):
            for c in "abcdefghijklmnopqrstuvwxyz":
                next_word = word[:i] + c + word[i+1:]

                if next_word == endWord:
                    return steps + 1

                if next_word in word_set and next_word not in visited:
                    visited.add(next_word)
                    queue.append((next_word, steps + 1))

    return 0   # no transformation sequence found


if __name__ == "__main__":
    print(ladder_length("hit", "cog", ["hot","dot","dog","lot","log","cog"]))  # 5
    print(ladder_length("hit", "cog", ["hot","dot","dog","lot","log"]))         # 0
