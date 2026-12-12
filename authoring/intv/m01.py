# Interview Module 1: how interviews are graded.
MOD[0] = 'int-m01'

CONCEPTS.update({
    'int.clarify': 'clarifying the problem and examples',
    'int.bigo': 'stating time and space complexity',
    'int.communicate': 'brute force first, then optimise, talking throughout',
})

lesson(1, 'Clarify before coding', 12, ['int.clarify'], [
    teach('What interviewers score', '''
        Coding interviews grade four things: **problem solving**, **coding**, **communication**, and **verification** (testing your own code). Jumping straight into code loses points even if it works.

        Start every problem by restating it and asking: input size? empty input? duplicates? negative numbers? return what if no answer? Then write 2-3 examples, including an edge case.
    '''),
    sread('Turning questions into examples', [
        line('def two_sum_examples():', 'Examples you would agree on with the interviewer.'),
        line('    return [([2, 7, 11, 15], 9, (0, 1)), ([3, 3], 6, (0, 1)), ([1, 2], 7, None)]', 'Normal, duplicate, and no-answer cases.'),
        line('for nums, target, expect in two_sum_examples(): print(nums, target, "->", expect)', '', ('Which case covers "no answer"?', ['`[1, 2]` with 7', '`[3, 3]` with 6'], 0, '')),
    ], output='[2, 7, 11, 15] 9 -> (0, 1)\n[3, 3] 6 -> (0, 1)\n[1, 2] 7 -> None'),
    teach('Edge cases to always ask about', '''
        Empty input, one element, all equal, very large input, negative numbers, and what to return when there's no valid answer.
    '''),
    sread('Edge-case checklist', [
        line('edges = ["empty", "single item", "duplicates", "negatives", "no answer"]', ''),
        line('print(len(edges), "questions before coding")', '', ('How many?', ['5', '0'], 0, '')),
    ], output='5 questions before coding'),
    quiz(
        ('What should you do first in a coding interview?', ['Restate the problem and ask clarifying questions', 'Start typing code'], 0, ''),
        ('Why write examples first?', ['They pin down the expected behaviour', 'To fill time'], 0, ''),
    ),
    typealong('Examples as tests', '''
        ```
        PASS [2, 7, 11, 15] 9
        PASS [1, 2] 7
        ```
    ''', ['int.clarify'], [
        walk('A brute-force solution to test against', '', '', 'def two_sum(nums, target):\n    for i in range(len(nums)):\n        for j in range(i + 1, len(nums)):\n            if nums[i] + nums[j] == target:\n                return (i, j)\n    return None', '', [pattern('fn', r'def\s+two_sum', 'Define two_sum.')]),
        walk('Run the agreed examples as tests', '', '', 'for nums, target, expect in [([2, 7, 11, 15], 9, (0, 1)), ([1, 2], 7, None)]:\n    assert two_sum(nums, target) == expect\n    print("PASS", nums, target)', '', [out('tests', 'PASS [2, 7, 11, 15] 9\nPASS [1, 2] 7')]),
    ]),
    assignment('Edge case first', '''
        Write `max_of(nums)` that returns None for an empty list, else the maximum. Print `max_of([])` and `max_of([3, 9, 2])`: `None` then `9`.
    ''', ['Prints `None` then `9`'],
        'def max_of(nums):\n    if not nums:\n        return None\n    return max(nums)\n\nprint(max_of([]))\nprint(max_of([3, 9, 2]))', ['int.clarify'],
        [out('Prints `None` then `9`', 'None\n9')], ['Handle empty first.']),
], [('What do coding interviews grade?', 'Problem solving, coding, communication and verification.')])

lesson(2, 'Big-O out loud', 15, ['int.bigo'], [
    teach('Every solution has a cost', '''
        State time and space complexity for every solution:

        | Big-O | example |
        |---|---|
        | O(1) | dict lookup |
        | O(log n) | binary search |
        | O(n) | one pass |
        | O(n log n) | sorting |
        | O(n²) | nested loops |

        Drop constants and keep the dominant term. Space counts the **extra** memory you allocate.
    '''),
    sread('Counting operations', [
        line('n = 1000', ''),
        line('ops = {"O(n)": n, "O(n log n)": n * 10, "O(n^2)": n * n}', 'log2(1000) ≈ 10.'),
        line('for k, v in ops.items(): print(k, v)', '', ('Which is largest?', ['O(n^2)', 'O(n log n)'], 0, '')),
    ], output='O(n) 1000\nO(n log n) 10000\nO(n^2) 1000000'),
    teach('Input size hints', '''
        Constraints hint at the intended complexity: n ≤ 20 allows exponential; n ≤ 10⁴ allows O(n²); n ≤ 10⁶ needs O(n log n) or O(n).
    '''),
    sread('Feasibility', [
        line('budget = 10**8', 'Roughly what fits in a second.'),
        line('for n in [10**4, 10**6]: print(n, "n^2 ok" if n * n <= budget else "n^2 too slow")', '', ('Is O(n²) ok for a million?', ['No', 'Yes'], 0, '')),
    ], output='10000 n^2 ok\n1000000 n^2 too slow'),
    quiz(
        ('Complexity of two nested loops over n?', ['O(n²)', 'O(n)'], 0, ''),
        ('n ≤ 10⁶ suggests at most?', ['O(n log n)', 'O(n²)'], 0, ''),
    ),
    typealong('Contains duplicate, two ways', '''
        ```
        brute: True
        set: True
        ```
    ''', ['int.bigo'], [
        walk('O(n²) brute force', '', '', 'def dup_brute(nums):\n    for i in range(len(nums)):\n        for j in range(i + 1, len(nums)):\n            if nums[i] == nums[j]:\n                return True\n    return False\n\nprint("brute:", dup_brute([1, 2, 3, 1]))', '', [out('brute', 'brute: True')]),
        walk('O(n) time, O(n) space with a set', '', '', 'def dup_set(nums):\n    seen = set()\n    for x in nums:\n        if x in seen:\n            return True\n        seen.add(x)\n    return False\n\nprint("set:", dup_set([1, 2, 3, 1]))', '', [out('set', 'brute: True\nset: True')]),
    ]),
    assignment('Sum in one pass', '''
        Write an O(n) `total(nums)` with a single loop and print `total([4, 8, 15, 16, 23, 42])`: `108`.
    ''', ['Prints `108`'],
        'def total(nums):\n    s = 0\n    for x in nums:\n        s += x\n    return s\n\nprint(total([4, 8, 15, 16, 23, 42]))', ['int.bigo'],
        [out('Prints `108`', '108')], ['One loop is O(n).']),
], [('What does space complexity count?', 'The extra memory the algorithm allocates.')])

lesson(3, 'Brute force, then optimise', 15, ['int.communicate'], [
    teach('The winning rhythm', '''
        1. Say the brute-force idea and its complexity, even if slow.
        2. Find the bottleneck ("the inner loop searches for the complement").
        3. Pick a data structure that removes it ("a hash map makes that O(1)").
        4. Code the better version, narrating.
        5. Test with your examples, then edge cases.

        Thinking aloud lets the interviewer give hints and credit your reasoning.
    '''),
    sread('Narrated optimisation', [
        line('def two_sum(nums, target):', ''),
        line('    seen = {}', '"Store value → index so each complement lookup is O(1)."'),
        line('    for i, x in enumerate(nums):', ''),
        line('        if target - x in seen: return (seen[target - x], i)', ''),
        line('        seen[x] = i', ''),
        line('print(two_sum([2, 7, 11, 15], 9), two_sum([3, 2, 4], 6))', '', ('Second result?', ['`(1, 2)`', '`(0, 0)`'], 0, '')),
    ], output='(0, 1) (1, 2)'),
    teach('Verify before saying done', '''
        Walk your code through one example by hand, line by line, out loud. Interviewers love catching their own bugs being caught.
    '''),
    sread('Dry run', [
        line('trace = []', ''),
        line('seen = {}', ''),
        line('for i, x in enumerate([3, 2, 4]):', ''),
        line('    trace.append((i, x, 6 - x in seen)); seen[x] = i', ''),
        line('print(trace)', '', ('At which index is the complement first found?', ['2', '1'], 0, '')),
    ], output='[(0, 3, False), (1, 2, False), (2, 4, True)]'),
    quiz(
        ('Should you mention the brute force?', ['Yes, with its complexity', 'No, it looks bad'], 0, ''),
        ('Why think aloud?', ['The interviewer can follow, hint and credit you', 'It is required by law'], 0, ''),
    ),
    typealong('First unique character', '''
        ```
        brute: 3
        counted: 3
        ```
    ''', ['int.communicate', 'int.bigo'], [
        walk('Brute force: count each character with str.count (O(n²))', '', '', 'def first_unique_brute(s):\n    for i, ch in enumerate(s):\n        if s.count(ch) == 1:\n            return i\n    return -1\n\nprint("brute:", first_unique_brute("aabcb"))', '', [out('brute', 'brute: 3')]),
        walk('Optimise: count once with a dict, then scan (O(n))', '', '', 'def first_unique(s):\n    counts = {}\n    for ch in s:\n        counts[ch] = counts.get(ch, 0) + 1\n    for i, ch in enumerate(s):\n        if counts[ch] == 1:\n            return i\n    return -1\n\nprint("counted:", first_unique("aabcb"))', '', [out('counted', 'brute: 3\ncounted: 3')]),
    ]),
    assignment('Missing number', '''
        Numbers 0..n with one missing: write `missing(nums)` using `n * (n + 1) // 2 - sum(nums)` (O(n)) and print `missing([3, 0, 1])`: `2`.
    ''', ['Prints `2`'],
        'def missing(nums):\n    n = len(nums)\n    return n * (n + 1) // 2 - sum(nums)\n\nprint(missing([3, 0, 1]))', ['int.communicate'],
        [out('Prints `2`', '2')], ['Expected sum minus actual sum.']),
], [('Interview rhythm?', 'Clarify, brute force, find the bottleneck, optimise, test.')])
