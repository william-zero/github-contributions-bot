"""
Word Ladder Solver: finds shortest path between two words
by changing one letter at a time (each step must be a real word).
"""

from collections import deque

SMALL_DICT = {
    "cat", "bat", "hat", "hot", "hop", "top", "tap", "map", "mat",
    "sat", "set", "net", "met", "men", "hen", "ten", "tan", "tin",
    "bin", "bit", "sit", "six", "mix", "max", "wax", "tax", "tar",
    "bar", "car", "far", "fan", "can", "ban", "man", "pan", "ran",
    "rat", "rut", "but", "cut", "cup", "pup", "pub", "hub", "hug",
    "bug", "mug", "mud", "bud", "bad", "bed", "red", "rod", "cod",
    "cod", "dog", "fog", "log", "lot", "cot", "got", "gut", "gun",
    "sun", "bun", "fun", "run", "pun", "pin", "pig", "big", "bag",
}


def word_ladder(start: str, end: str, dictionary: set) -> list[str] | None:
    if start == end:
        return [start]
    if start not in dictionary or end not in dictionary:
        return None

    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current = path[-1]

        for i in range(len(current)):
            for c in "abcdefghijklmnopqrstuvwxyz":
                neighbor = current[:i] + c + current[i+1:]
                if neighbor == end:
                    return path + [end]
                if neighbor in dictionary and neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(path + [neighbor])
    return None


if __name__ == "__main__":
    pairs = [("cat", "dog"), ("hot", "rod"), ("bat", "mud"), ("run", "big")]
    for start, end in pairs:
        result = word_ladder(start, end, SMALL_DICT)
        if result:
            print(f"{start} → {end}: {' → '.join(result)} ({len(result)-1} steps)")
        else:
            print(f"{start} → {end}: no path found in small dictionary")
