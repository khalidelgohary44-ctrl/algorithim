from collections import defaultdict, deque


def build_buckets(words):
    buckets = defaultdict(list)
    for word in words:
        for i in range(len(word)):
            pattern = word[:i] + "*" + word[i + 1 :]
            buckets[pattern].append(word)
    return buckets


def word_ladder(start_word, end_word, word_list):
    words = set(word_list)
    words.add(start_word)
    if end_word not in words:
        return []

    buckets = build_buckets(words)
    queue = deque([start_word])
    parent = {start_word: None}

    while queue:
        current = queue.popleft()
        if current == end_word:
            break

        for i in range(len(current)):
            pattern = current[:i] + "*" + current[i + 1 :]
            for neighbor in buckets.get(pattern, []):
                if neighbor not in parent:
                    parent[neighbor] = current
                    queue.append(neighbor)

    if end_word not in parent:
        return []

    path = []
    curr = end_word
    while curr is not None:
        path.append(curr)
        curr = parent[curr]
    path.reverse()
    return path


if __name__ == "__main__":
    words = ["hot", "dot", "dog", "lot", "log", "cog"]
    ladder = word_ladder("hit", "cog", words)
    print("Ladder:", " -> ".join(ladder))
    print("Words:", len(ladder), "Changes:", max(0, len(ladder) - 1))