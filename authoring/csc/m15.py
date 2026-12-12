# CS Module 15: string algorithms.
MOD[0] = 'cs-m15'

CONCEPTS.update({
    'cs.naive-match': 'naive pattern matching',
    'cs.kmp': 'KMP and prefix functions',
    'cs.rabin-karp': 'rolling hashes (Rabin-Karp)',
})

lesson(1, 'Naive matching', 12, ['cs.naive-match'], [
    teach('Slide and compare', '''
        Find pattern P (length m) in text T (length n): try every starting position and compare characters. Worst case O(n·m) (e.g. T = "aaaa…ab", P = "aaab").

        Python's `str.find` uses a much smarter algorithm, but understanding the naive one shows what the clever ones improve.
    '''),
    pread('All occurrences', [
        line('def find_all(t, p):', ''),
        line('    return [i for i in range(len(t) - len(p) + 1) if t[i:i + len(p)] == p]', ''),
        line('print(find_all("abracadabra", "abra"))', ''),
    ]),
    teach('Counting comparisons', '''
        Repetitive text makes the naive method redo work.
    '''),
    pread('Worst case', [
        line('def comparisons(t, p):', ''),
        line('    c = 0', ''),
        line('    for i in range(len(t) - len(p) + 1):', ''),
        line('        for j in range(len(p)):', ''),
        line('            c += 1', ''),
        line('            if t[i + j] != p[j]: break', ''),
        line('    return c', ''),
        line('print(comparisons("a" * 50 + "b", "a" * 9 + "b"))', '', ('Roughly n·m?', ['Yes', 'No'], 0, '')),
    ]),
    quiz(
        ('Naive matching worst case?', ['O(n·m)', 'O(n)'], 0, ''),
        ('Where does it waste work?', ['Re-comparing characters it already saw', 'Nowhere'], 0, ''),
    ),
    typealong('Search a log', '''
        ```
        ```
    ''', ['cs.naive-match'], pwalks('', [
        ('A naive search function', '', 'def search(t, p):\n    hits = []\n    for i in range(len(t) - len(p) + 1):\n        if t[i:i + len(p)] == p:\n            hits.append(i)\n    return hits\n\nprint(search("ERR ok ERR ok ok ERR", "ERR"))', ''),
        ('Overlapping matches count too', '', 'print(search("aaaa", "aa"))', ''),
    ])),
    passign('Count a word', '''
        Count occurrences of `"rx"` in `"rx7 rx8 rotary rx-vision"` with the naive method.
    ''', 'Prints 3', 't, p = "rx7 rx8 rotary rx-vision", "rx"\nprint(sum(1 for i in range(len(t) - len(p) + 1) if t[i:i + len(p)] == p))', ['cs.naive-match'], ['Check every start position.']),
], [('How does naive matching work?', 'Compare the pattern at every starting position.')])

lesson(2, 'KMP', 15, ['cs.kmp'], [
    teach('Never look back', '''
        **Knuth-Morris-Pratt** never moves backwards in the text. It precomputes the **prefix function** π: π[i] = length of the longest proper prefix of P[:i+1] that is also a suffix. On a mismatch, jump the pattern using π instead of restarting. O(n + m).
    '''),
    pread('Prefix function', [
        line('def prefix_function(p):', ''),
        line('    pi, k = [0] * len(p), 0', ''),
        line('    for i in range(1, len(p)):', ''),
        line('        while k and p[i] != p[k]: k = pi[k - 1]', ''),
        line('        if p[i] == p[k]: k += 1', ''),
        line('        pi[i] = k', ''),
        line('    return pi', ''),
        line('print(prefix_function("ababaca"))', ''),
    ]),
    teach('Matching with π', '''
        Scan the text once, advancing k on matches and falling back via π on mismatches.
    '''),
    pread('KMP search', [
        line('def kmp(t, p):', ''),
        line('    pi, k, hits = [0] * len(p), 0, []', ''),
        line('    for i in range(1, len(p)):', ''),
        line('        while k and p[i] != p[k]: k = pi[k - 1]', ''),
        line('        if p[i] == p[k]: k += 1', ''),
        line('        pi[i] = k', ''),
        line('    k = 0', ''),
        line('    for i, ch in enumerate(t):', ''),
        line('        while k and ch != p[k]: k = pi[k - 1]', ''),
        line('        if ch == p[k]: k += 1', ''),
        line('        if k == len(p): hits.append(i - k + 1); k = pi[k - 1]', ''),
        line('    return hits', ''),
        line('print(kmp("abababcab", "abab"))', ''),
    ]),
    quiz(
        ('KMP complexity?', ['O(n + m)', 'O(n·m)'], 0, ''),
        ('What does π store?', ['Longest proper prefix that is also a suffix', 'Character counts'], 0, ''),
    ),
    typealong('Period of a string', '''
        ```
        ```
    ''', ['cs.kmp'], pwalks('', [
        ('Prefix function', '', 'def pf(s):\n    pi, k = [0] * len(s), 0\n    for i in range(1, len(s)):\n        while k and s[i] != s[k]:\n            k = pi[k - 1]\n        if s[i] == s[k]:\n            k += 1\n        pi[i] = k\n    return pi\n\nprint(pf("abcabcabc"))', ''),
        ('Smallest repeating unit = n - π[n-1] when it divides n', '', 'def period(s):\n    p = len(s) - pf(s)[-1]\n    return p if len(s) % p == 0 else len(s)\n\nprint(period("abcabcabc"), period("rotor"))', ''),
    ])),
    passign('Prefix function', '''
        Print the prefix function of `"aabaaab"`.
    ''', 'Prints the π array', 'p = "aabaaab"\npi, k = [0] * len(p), 0\nfor i in range(1, len(p)):\n    while k and p[i] != p[k]:\n        k = pi[k - 1]\n    if p[i] == p[k]:\n        k += 1\n    pi[i] = k\nprint(pi)', ['cs.kmp'], ['Same loop as the lesson.']),
], [('Why is KMP linear?', 'It never re-reads text characters, using π to skip ahead.')])

lesson(3, 'Rolling hashes', 15, ['cs.rabin-karp'], [
    teach('Compare numbers, not strings', '''
        **Rabin-Karp** hashes the pattern and each window of the text. A **rolling hash** updates the window's hash in O(1) when it slides: subtract the leaving character, multiply, add the entering one (mod a prime). Compare strings only when hashes match. Expected O(n + m); great for searching many patterns or finding duplicate substrings.
    '''),
    pread('Rolling update', [
        line('B, M = 256, 1_000_000_007', ''),
        line('def h(s):', ''),
        line('    v = 0', ''),
        line('    for ch in s: v = (v * B + ord(ch)) % M', ''),
        line('    return v', ''),
        line('t, m = "turbo", 3', ''),
        line('cur = h(t[:m]); high = pow(B, m - 1, M)', ''),
        line('cur = ((cur - ord(t[0]) * high) * B + ord(t[m])) % M', 'Slide from "tur" to "urb".'),
        line('print(cur == h("urb"))', '', ('Does the rolled hash match?', ['Yes', 'No'], 0, '')),
    ]),
    teach('False positives', '''
        Different strings can share a hash (collision), so always verify a hash match by comparing the actual strings.
    '''),
    pread('Verify on match', [
        line('B, M = 256, 101', 'A tiny modulus makes collisions likely.'),
        line('def h(s):', ''),
        line('    v = 0', ''),
        line('    for ch in s: v = (v * B + ord(ch)) % M', ''),
        line('    return v', ''),
        line('words = [chr(x) + chr(y) for x in range(97, 123) for y in range(97, 123)]', 'Every two-letter string.'),
        line('twin = next(w for w in words if w != "ab" and h(w) == h("ab"))', 'Find one that collides with "ab".'),
        line('print(twin, h(twin) == h("ab"), twin == "ab")', '', ('Are the strings equal?', ['No: same hash, different text', 'Yes'], 0, '')),
    ]),
    quiz(
        ('What makes Rabin-Karp fast?', ['O(1) rolling hash updates', 'Sorting'], 0, ''),
        ('Why verify on a hash match?', ['Collisions are possible', 'It is not needed'], 0, ''),
    ),
    typealong('Rabin-Karp search', '''
        ```
        ```
    ''', ['cs.rabin-karp'], pwalks('', [
        ('Hash setup', '', 'B, M = 256, 1_000_000_007\n\ndef h(s):\n    v = 0\n    for ch in s:\n        v = (v * B + ord(ch)) % M\n    return v\n\nprint(h("ab"))', ''),
        ('Slide a window, verify matches', '', 'def rk(t, p):\n    m = len(p)\n    if m > len(t):\n        return []\n    target, cur, high = h(p), h(t[:m]), pow(B, m - 1, M)\n    hits = []\n    for i in range(len(t) - m + 1):\n        if cur == target and t[i:i + m] == p:\n            hits.append(i)\n        if i + m < len(t):\n            cur = ((cur - ord(t[i]) * high) * B + ord(t[i + m])) % M\n    return hits\n\nprint(rk("seal seat sea seal", "seal"))', ''),
    ])),
    passign('Duplicate window', '''
        Find whether any length-3 substring appears twice in `"rotorotor"` using a set of window hashes (Python `hash` of the slice is fine) and print the answer.
    ''', 'Prints True', 's, k = "rotorotor", 3\nseen = set()\ndup = False\nfor i in range(len(s) - k + 1):\n    w = s[i:i + k]\n    if w in seen:\n        dup = True\n        break\n    seen.add(w)\nprint(dup)', ['cs.rabin-karp'], ['A set of windows.']),
], [('What is a rolling hash?', 'A hash that updates in O(1) as a window slides over the text.')])
