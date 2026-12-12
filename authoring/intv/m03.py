# Interview Module 3: two pointers.
MOD[0] = 'int-m03'

CONCEPTS.update({
    'int.opposite': 'two pointers from both ends',
    'int.samedir': 'read/write pointers moving the same way',
    'int.threesum': 'sorting plus two pointers',
})

lesson(1, 'From both ends', 12, ['int.opposite'], [
    teach('Squeeze inwards', '''
        On a **sorted** array or a string, put one pointer at each end and move them towards each other. Each step discards options, so it's O(n) time and O(1) space.

        Classic uses: palindrome check, pair with a target sum in a sorted array, container with most water, reversing in place.
    '''),
    sread('Palindrome', [
        line('def is_pal(s):', ''),
        line('    l, r = 0, len(s) - 1', ''),
        line('    while l < r:', ''),
        line('        if s[l] != s[r]: return False', ''),
        line('        l += 1; r -= 1', ''),
        line('    return True', ''),
        line('print(is_pal("racecar"), is_pal("rotor"), is_pal("rx7"))', '', ('Last result?', ['False', 'True'], 0, '')),
    ], output='True True False'),
    teach('Sorted pair sum', '''
        If the sum is too small, move the left pointer right (bigger value); too big, move the right pointer left.
    '''),
    sread('Pair sum', [
        line('def pair(nums, t):', ''),
        line('    l, r = 0, len(nums) - 1', ''),
        line('    while l < r:', ''),
        line('        s = nums[l] + nums[r]', ''),
        line('        if s == t: return (nums[l], nums[r])', ''),
        line('        if s < t: l += 1', ''),
        line('        else: r -= 1', ''),
        line('print(pair([1, 3, 4, 6, 9], 10))', '', ('What prints?', ['`(1, 9)`', '`(4, 6)`'], 0, 'The first pair found from the outside in.')),
    ], output='(1, 9)'),
    quiz(
        ('What must be true for the sorted pair-sum trick?', ['The array is sorted', 'All values are positive'], 0, ''),
        ('Space used by two pointers?', ['O(1)', 'O(n)'], 0, ''),
    ),
    typealong('Valid palindrome (letters only)', '''
        ```
        True
        False
        ```
    ''', ['int.opposite'], [
        walk('Skip non-alphanumerics and compare lowercase', '', '', 'def valid(s):\n    l, r = 0, len(s) - 1\n    while l < r:\n        if not s[l].isalnum():\n            l += 1\n        elif not s[r].isalnum():\n            r -= 1\n        elif s[l].lower() != s[r].lower():\n            return False\n        else:\n            l += 1\n            r -= 1\n    return True', '', [pattern('valid', r'def\s+valid', 'Define valid.')]),
        walk('Test two phrases', '', '', 'print(valid("A man, a plan, a canal: Panama"))\nprint(valid("race a car"))', '', [out('valid', 'True\nFalse')]),
    ]),
    assignment('Reverse in place', '''
        Reverse the list `["R", "X", "-", "7"]` in place with two pointers (swap and move inwards) and print it: `['7', '-', 'X', 'R']`.
    ''', ["Prints `['7', '-', 'X', 'R']`"],
        'a = ["R", "X", "-", "7"]\nl, r = 0, len(a) - 1\nwhile l < r:\n    a[l], a[r] = a[r], a[l]\n    l += 1\n    r -= 1\nprint(a)', ['int.opposite'],
        [out("Prints `['7', '-', 'X', 'R']`", "['7', '-', 'X', 'R']")], ['Swap, then move both.']),
], [('When do two pointers from both ends work?', 'On sorted arrays or symmetric checks like palindromes.')])

lesson(2, 'Read and write pointers', 12, ['int.samedir'], [
    teach('Compacting in place', '''
        A **read** pointer scans every item; a **write** pointer marks where the next kept item goes. Items are copied forward over the ones you discard. O(n) time, O(1) extra space.

        Uses: remove duplicates from a sorted array, move zeros to the end, remove a value.
    '''),
    sread('Remove duplicates (sorted)', [
        line('nums = [1, 1, 2, 3, 3, 3, 4]', ''),
        line('w = 1', 'The first item is always kept.'),
        line('for r in range(1, len(nums)):', ''),
        line('    if nums[r] != nums[w - 1]: nums[w] = nums[r]; w += 1', ''),
        line('print(w, nums[:w])', '', ('How many unique?', ['4', '7'], 0, '')),
    ], output='4 [1, 2, 3, 4]'),
    teach('Move zeros', '''
        Write non-zeros forward, then fill the rest with zeros. Order of non-zeros is preserved.
    '''),
    sread('Move zeros', [
        line('a = [0, 1, 0, 3, 12]', ''),
        line('w = 0', ''),
        line('for x in a:', ''),
        line('    if x: a[w] = x; w += 1', ''),
        line('for i in range(w, len(a)): a[i] = 0', ''),
        line('print(a)', '', ('What prints?', ['`[1, 3, 12, 0, 0]`', '`[0, 0, 1, 3, 12]`'], 0, '')),
    ], output='[1, 3, 12, 0, 0]'),
    quiz(
        ('What does the write pointer mark?', ['Where the next kept item goes', 'The end of the array'], 0, ''),
        ('Extra space for in-place compaction?', ['O(1)', 'O(n)'], 0, ''),
    ),
    typealong('Remove a value', '''
        ```
        2 [2, 2]
        ```
    ''', ['int.samedir'], [
        walk('Write `remove(nums, val)` returning the new length', '', '', 'def remove(nums, val):\n    w = 0\n    for x in nums:\n        if x != val:\n            nums[w] = x\n            w += 1\n    return w', '', [pattern('remove', r'def\s+remove', 'Define remove.')]),
        walk('Remove 3 from [3, 2, 2, 3]', '', '', 'nums = [3, 2, 2, 3]\nk = remove(nums, 3)\nprint(k, nums[:k])', '', [out('removed', '2 [2, 2]')]),
    ]),
    assignment('Is subsequence', '''
        Write `is_sub(s, t)` with one pointer in s advancing on matches while you scan t. Print `is_sub("ace", "abcde")` and `is_sub("aec", "abcde")`: `True` then `False`.
    ''', ['Prints `True` then `False`'],
        'def is_sub(s, t):\n    i = 0\n    for ch in t:\n        if i < len(s) and s[i] == ch:\n            i += 1\n    return i == len(s)\n\nprint(is_sub("ace", "abcde"))\nprint(is_sub("aec", "abcde"))', ['int.samedir'],
        [out('Prints `True` then `False`', 'True\nFalse')], ['Advance i only on a match.']),
], [('Read/write pointer pattern is used for?', 'Filtering or compacting an array in place.')])

lesson(3, 'Sort, then two pointers', 15, ['int.threesum'], [
    teach('3Sum', '''
        "Find all unique triples summing to 0": brute force is O(n³). Sort first (O(n log n)), fix one number, then use the two-pointer pair search on the rest: O(n²) total.

        Skip equal neighbours to avoid duplicate triples.
    '''),
    sread('Fix one, search two', [
        line('nums = sorted([-1, 0, 1, 2, -1, -4])', ''),
        line('print(nums)', '', ('Smallest value?', ['-4', '-1'], 0, '')),
    ], output='[-4, -1, -1, 0, 1, 2]'),
    teach('Skipping duplicates', '''
        After finding a triple, move both pointers past equal values; when fixing `i`, skip if `nums[i] == nums[i-1]`.
    '''),
    sread('Skip equal neighbours', [
        line('nums = [-1, -1, 0, 1]', ''),
        line('starts = [i for i in range(len(nums)) if i == 0 or nums[i] != nums[i - 1]]', ''),
        line('print(starts)', '', ('Is index 1 skipped?', ['Yes', 'No'], 0, '')),
    ], output='[0, 2, 3]'),
    quiz(
        ('Complexity of sort + two pointers for 3Sum?', ['O(n²)', 'O(n³)'], 0, ''),
        ('Why skip equal neighbours?', ['To avoid duplicate triples', 'For speed only'], 0, ''),
    ),
    typealong('3Sum', '''
        ```
        [[-1, -1, 2], [-1, 0, 1]]
        ```
    ''', ['int.threesum', 'int.opposite'], [
        walk('Sort and fix each first number, skipping duplicates', '', '', 'def three_sum(nums):\n    nums = sorted(nums)\n    out = []\n    for i in range(len(nums) - 2):\n        if i > 0 and nums[i] == nums[i - 1]:\n            continue\n        l, r = i + 1, len(nums) - 1\n        while l < r:\n            s = nums[i] + nums[l] + nums[r]\n            if s < 0:\n                l += 1\n            elif s > 0:\n                r -= 1\n            else:\n                out.append([nums[i], nums[l], nums[r]])\n                while l < r and nums[l] == nums[l + 1]:\n                    l += 1\n                l += 1\n                r -= 1\n    return out', '', [pattern('3sum', r'def\s+three_sum', 'Define three_sum.')]),
        walk('Run the classic example', '', '', 'print(three_sum([-1, 0, 1, 2, -1, -4]))', '', [out('3sum', '[[-1, -1, 2], [-1, 0, 1]]')]),
    ]),
    assignment('Closest pair to target', '''
        In sorted `[1, 4, 6, 9]`, use two pointers to find the pair whose sum is closest to 12, and print that sum.
    ''', ['Prints `13`'],
        'nums = [1, 4, 6, 9]\nt = 12\nl, r = 0, len(nums) - 1\nbest = nums[l] + nums[r]\nwhile l < r:\n    s = nums[l] + nums[r]\n    if abs(s - t) < abs(best - t):\n        best = s\n    if s < t:\n        l += 1\n    else:\n        r -= 1\nprint(best)', ['int.threesum'],
        [out('Prints `13`', '13')], ['Track the best as you squeeze.']),
], [('How do you cut 3Sum from O(n³) to O(n²)?', 'Sort, fix one value, two-pointer the rest.')])
