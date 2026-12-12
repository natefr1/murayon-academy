# Interview Module 2: hash mapping.
MOD[0] = 'int-m02'

CONCEPTS.update({
    'int.hashmap': 'hash maps for O(1) lookup',
    'int.counting': 'counting with dicts and Counter',
    'int.grouping': 'grouping by a computed key',
})

lesson(1, 'Lookup in O(1)', 12, ['int.hashmap'], [
    teach('The most useful interview tool', '''
        A dict (hash map) gives average O(1) insert and lookup. Whenever a brute force asks "have I seen X before?" or "where is X?", a dict usually removes a loop.

        Patterns: value → index, value → count, key → list of items, prefix sum → first index.
    '''),
    sread('Value to index', [
        line('nums = [10, 20, 30]', ''),
        line('where = {x: i for i, x in enumerate(nums)}', 'A dict comprehension.'),
        line('print(where[30], 40 in where)', '', ('What prints?', ['`2 False`', '`30 True`'], 0, '')),
    ], output='2 False'),
    teach('Sets for membership', '''
        A set is a dict without values: perfect for "seen" checks.
    '''),
    sread('Intersection', [
        line('a, b = [1, 2, 2, 3], [2, 3, 4]', ''),
        line('print(sorted(set(a) & set(b)))', '`&` is set intersection.', ('What prints?', ['`[2, 3]`', '`[2, 2, 3]`'], 0, '')),
    ], output='[2, 3]'),
    quiz(
        ('Average cost of dict lookup?', ['O(1)', 'O(n)'], 0, ''),
        ('Which question signals a hash map?', ['"Have I seen this before?"', '"What is the median?"'], 0, ''),
    ),
    typealong('Two sum', '''
        ```
        (1, 3)
        None
        ```
    ''', ['int.hashmap'], [
        walk('Map each value to its index while scanning', '', '', 'def two_sum(nums, target):\n    seen = {}\n    for i, x in enumerate(nums):\n        if target - x in seen:\n            return (seen[target - x], i)\n        seen[x] = i\n    return None', '', [pattern('seen', r'seen\[x\]\s*=\s*i', 'Store value → index.')]),
        walk('Test a hit and a miss', '', '', 'print(two_sum([1, 4, 6, 5], 9))\nprint(two_sum([1, 2], 10))', '', [out('twosum', '(1, 3)\nNone')]),
    ]),
    assignment('Isomorphic strings', '''
        Write `iso(s, t)`: True if characters of s can be replaced consistently to get t (`"egg"`/`"add"` True, `"foo"`/`"bar"` False). Use two dicts. Print both results: `True` then `False`.
    ''', ['Prints `True` then `False`'],
        'def iso(s, t):\n    a, b = {}, {}\n    for x, y in zip(s, t):\n        if a.setdefault(x, y) != y or b.setdefault(y, x) != x:\n            return False\n    return len(s) == len(t)\n\nprint(iso("egg", "add"))\nprint(iso("foo", "bar"))', ['int.hashmap'],
        [out('Prints `True` then `False`', 'True\nFalse')], ['Map both directions.']),
], [('How does a hash map speed up two-sum?', 'It finds each complement in O(1) instead of scanning.')])

lesson(2, 'Counting', 12, ['int.counting'], [
    teach('Frequency maps', '''
        `collections.Counter` counts anything iterable: `Counter("banana")`. `.most_common(k)` gives the top k. Two counters are equal when their counts match, which solves anagram problems in O(n).
    '''),
    sread('Anagrams', [
        line('from collections import Counter', ''),
        line('print(Counter("listen") == Counter("silent"), Counter("rat") == Counter("car"))', '', ('What prints?', ['`True False`', '`True True`'], 0, '')),
        line('print(Counter("mississippi").most_common(2))', ''),
    ], output="True False\n[('i', 4), ('s', 4)]"),
    teach('Majority element', '''
        Count everything, then pick the value with count > n/2. (Boyer-Moore voting does it in O(1) space, a nice follow-up.)
    '''),
    sread('Majority', [
        line('from collections import Counter', ''),
        line('nums = [2, 2, 1, 1, 2, 2, 3]', ''),
        line('v, c = Counter(nums).most_common(1)[0]', ''),
        line('print(v if c > len(nums) // 2 else None)', '', ('What prints?', ['`2`', '`None`'], 0, '')),
    ], output='2'),
    quiz(
        ('How do you test two words are anagrams in O(n)?', ['Compare their Counters', 'Sort both and compare'], 0, 'Sorting works too but is O(n log n).'),
        ('What does most_common(1) return?', ['A list with the top (value, count)', 'Just the count'], 0, ''),
    ),
    typealong('Top K frequent', '''
        ```
        [1, 2]
        ```
    ''', ['int.counting'], [
        walk('Count with Counter', '', '', 'from collections import Counter\nnums = [1, 1, 1, 2, 2, 3]\ncounts = Counter(nums)', '', [pattern('counter', r'Counter\(nums\)', 'Count the numbers.')]),
        walk('Take the k = 2 most common values', '', '', 'print([v for v, _ in counts.most_common(2)])', '', [out('topk', '[1, 2]')]),
    ]),
    assignment('Ransom note', '''
        Can `note = "aab"` be built from the letters of `magazine = "baa"` (each used once)? Use Counter subtraction: `not (Counter(note) - Counter(magazine))`. Print `True`.
    ''', ['Prints `True`'],
        'from collections import Counter\nnote, magazine = "aab", "baa"\nprint(not (Counter(note) - Counter(magazine)))', ['int.counting'],
        [out('Prints `True`', 'True')], ['Subtraction drops counts at zero or below.']),
], [('Fast anagram check?', 'Compare character counts (Counter).')])

lesson(3, 'Grouping', 15, ['int.grouping'], [
    teach('Bucket by a key', '''
        Many problems are "group items that share X". Compute a **key** for each item and append it to `groups[key]` with `defaultdict(list)`.

        Group anagrams: the key is the sorted letters (`"eat"` → `"aet"`).
    '''),
    sread('Group by length', [
        line('from collections import defaultdict', ''),
        line('groups = defaultdict(list)', 'Missing keys start as [].'),
        line('for w in ["rx", "s13", "fd", "ae86"]: groups[len(w)].append(w)', ''),
        line('print(dict(groups))', '', ('Which words have length 2?', ["`['rx', 'fd']`", "`['rx']`"], 0, '')),
    ], output="{2: ['rx', 'fd'], 3: ['s13'], 4: ['ae86']}"),
    teach('Tuple keys', '''
        Keys must be hashable: strings, numbers, tuples. Use a tuple of counts as a key when sorting would be too slow.
    '''),
    sread('Sorted-letter key', [
        line('print("".join(sorted("eat")), "".join(sorted("tea")))', '', ('Same key?', ['Yes', 'No'], 0, '')),
    ], output='aet aet'),
    quiz(
        ('Key for grouping anagrams?', ['The sorted letters', 'The first letter'], 0, ''),
        ('Why defaultdict(list)?', ['Missing keys start as empty lists', 'It sorts keys'], 0, ''),
    ),
    typealong('Group anagrams', '''
        ```
        [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
        ```
    ''', ['int.grouping', 'int.hashmap'], [
        walk('Bucket words by their sorted letters', '', '', 'from collections import defaultdict\nwords = ["eat", "tea", "tan", "ate", "nat", "bat"]\ngroups = defaultdict(list)\nfor w in words:\n    groups["".join(sorted(w))].append(w)', '', [pattern('groups', r'groups\["".join\(sorted\(w\)\)\]', 'Use the sorted key.')]),
        walk('Print the groups in first-seen order', 'Dicts keep insertion order.', '', 'print(list(groups.values()))', '', [out('anagrams', "[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]")]),
    ]),
    assignment('Group by first letter', '''
        Group `["ava", "sam", "alex", "sue"]` by first letter and print the dict: `{'a': ['ava', 'alex'], 's': ['sam', 'sue']}`.
    ''', ["Prints the grouped dict"],
        'from collections import defaultdict\ngroups = defaultdict(list)\nfor name in ["ava", "sam", "alex", "sue"]:\n    groups[name[0]].append(name)\nprint(dict(groups))', ['int.grouping'],
        [out('Prints the grouped dict', "{'a': ['ava', 'alex'], 's': ['sam', 'sue']}")], ['Key is name[0].']),
], [('Pattern for grouping problems?', 'Compute a key per item and append to groups[key].')])
