# C Module 10: data structures.
MOD[0] = 'c-m10'

CONCEPTS.update({
    'c.linked-list': 'linked lists',
    'c.hash-table': 'hash tables',
    'c.trees': 'binary search trees',
})

lesson(1, 'Linked lists', 15, ['c.linked-list'], [
    teach('Nodes pointing to nodes', '''
        ```c
        typedef struct Node {
            int secs;
            struct Node *next;
        } Node;
        ```

        Each node is malloc'd and points to the next; the last points to NULL. Insert at the front in O(1); finding an element is O(n). Freeing means walking the list and freeing every node. Arrays usually beat lists for speed (cache), but lists teach pointers and appear in kernels and allocators.
    '''),
    cread('Push front and walk', [
        line('Node *head = NULL;', ''),
        line('for (int t = 57; t <= 59; t++) head = push(head, t);', 'Each push adds at the front.'),
        line('for (Node *n = head; n; n = n->next) printf("%d ", n->secs);', ''),
        line('printf("\\n");', ''),
        line('while (head) { Node *next = head->next; free(head); head = next; }', 'Free every node.', ('What prints?', ['`59 58 57`', '`57 58 59`'], 0, '')),
    ], output='59 58 57', inc=('stdio.h', 'stdlib.h'),
       pre=[line('typedef struct Node { int secs; struct Node *next; } Node;', ''), line('Node *push(Node *head, int secs) { Node *n = malloc(sizeof *n); if (!n) exit(1); n->secs = secs; n->next = head; return n; }', '')]),
    teach('Pointer to pointer', '''
        To modify the head inside a function, pass `Node **head`. `*head = n;` updates the caller's variable. This also makes removal code simple.
    '''),
    cread('Node ** for insertion', [
        line('Node *head = NULL;', ''),
        line('push2(&head, 58); push2(&head, 61);', ''),
        line('printf("%d\\n", head->secs);', ''),
        line('while (head) { Node *n = head->next; free(head); head = n; }', '', ('What prints?', ['`61`', '`58`'], 0, '')),
    ], output='61', inc=('stdio.h', 'stdlib.h'),
       pre=[line('typedef struct Node { int secs; struct Node *next; } Node;', ''), line('void push2(Node **head, int secs) { Node *n = malloc(sizeof *n); if (!n) exit(1); n->secs = secs; n->next = *head; *head = n; }', '')]),
    quiz(
        ('Cost of inserting at the front of a linked list?', ['O(1)', 'O(n)'], 0, ''),
        ('Why pass `Node **head`?', ['So the function can change the caller\'s head pointer', 'Speed'], 0, ''),
    ),
    typealong('Lap list', '''
        ```
        3 laps: 58 61 57
        best 57
        ```
    ''', ['c.linked-list', 'c.malloc', 'c.pointers'], [
        walk('Declare `Node`, `void append(Node **head, int secs)` (walk to the end) and `void list_free(Node *head)`', '', '', 'typedef struct Node {\n    int secs;\n    struct Node *next;\n} Node;\n\nvoid append(Node **head, int secs) {\n    Node *n = malloc(sizeof *n);\n    if (!n) exit(1);\n    n->secs = secs;\n    n->next = NULL;\n    while (*head) head = &(*head)->next;\n    *head = n;\n}\n\nvoid list_free(Node *head) {\n    while (head) {\n        Node *next = head->next;\n        free(head);\n        head = next;\n    }\n}', '`head = &(*head)->next` walks to the last next-pointer.',
             [pattern('append', r'void\s+append\s*\(\s*Node\s*\*\*\s*head', 'Take Node **.')]),
        walk('Append three laps, print count, items and best, then free', '', '', MAIN('Node *laps = NULL;\nappend(&laps, 58);\nappend(&laps, 61);\nappend(&laps, 57);\nint count = 0, best = 1 << 30;\nfor (Node *n = laps; n; n = n->next) {\n    count++;\n    if (n->secs < best) best = n->secs;\n}\nprintf("%d laps:", count);\nfor (Node *n = laps; n; n = n->next) printf(" %d", n->secs);\nprintf("\\nbest %d\\n", best);\nlist_free(laps);'), '',
             [out('list', '3 laps: 58 61 57\nbest 57')]),
    ], start=head('stdio.h', 'stdlib.h')),
    assignment('List length', '''
        Using a `Node` type, push 1, 2, 3 at the front, write `size_t list_len(const Node *n)` recursively, print `3`, and free the list.
    ''', ['Prints `3`'],
        prog('typedef struct Node {\n    int v;\n    struct Node *next;\n} Node;\n\nsize_t list_len(const Node *n) {\n    return n ? 1 + list_len(n->next) : 0;\n}\n\n' + MAIN('Node *head = NULL;\nfor (int i = 1; i <= 3; i++) {\n    Node *n = malloc(sizeof *n);\n    if (!n) return 1;\n    n->v = i;\n    n->next = head;\n    head = n;\n}\nprintf("%zu\\n", list_len(head));\nwhile (head) {\n    Node *next = head->next;\n    free(head);\n    head = next;\n}'), ('stdio.h', 'stdlib.h')), ['c.linked-list'],
        [out('Prints `3`', '3')], ['Base case: NULL is 0.']),
], [('How do you free a linked list?', 'Walk it, saving next before freeing each node.')])

lesson(2, 'Hash tables', 15, ['c.hash-table'], [
    teach('O(1) lookups', '''
        A hash table maps keys to buckets with a **hash function**:

        ```c
        unsigned long hash(const char *s) {        // djb2
            unsigned long h = 5381;
            for (; *s; s++) h = h * 33 + (unsigned char)*s;
            return h;
        }
        size_t bucket = hash(key) % NBUCKETS;
        ```

        Collisions (two keys, same bucket) are handled with a small linked list per bucket (chaining) or by probing the next slot. Python dicts, C++ unordered_map and Java HashMap all work this way.
    '''),
    cread('Hashing', [
        line('printf("%lu %lu\\n", hash("Ava") % 8, hash("Sam") % 8);', 'Each key lands in a bucket 0..7.', ('Are the buckets always different?', ['No: collisions happen', 'Yes'], 0, '')),
    ], output='1 2', pre=[line('unsigned long hash(const char *s) { unsigned long h = 5381; for (; *s; s++) h = h * 33 + (unsigned char)*s; return h; }', '')]),
    teach('Load factor', '''
        When entries / buckets grows past ~0.75, chains get long; real tables resize (double buckets and rehash). For this lesson a fixed size is enough.
    '''),
    cread('Linear probing', [
        line('const char *slots[4] = {0};', ''),
        line('const char *keys[] = {"a", "e"};', '"a" and "e" collide mod 4 here.'),
        line('for (int k = 0; k < 2; k++) { size_t i = (unsigned char)keys[k][0] % 4; while (slots[i]) i = (i + 1) % 4; slots[i] = keys[k]; }', 'Probe forward to the next free slot.'),
        line('printf("%s %s\\n", slots[1], slots[2]);', '', ('What prints?', ['`a e`', '`e a`'], 0, "'a' is 97 → slot 1; 'e' is 101 → slot 1, taken → slot 2.")),
    ], output='a e'),
    quiz(
        ('What is a collision?', ['Two keys in the same bucket', 'A crash'], 0, ''),
        ('Two strategies for collisions?', ['Chaining and open addressing (probing)', 'Sorting and searching'], 0, ''),
    ),
    typealong('Best lap per driver', '''
        ```
        Ava 56
        Sam 57
        Lee 60
        ```
    ''', ['c.hash-table', 'c.strings', 'c.linked-list'], [
        walk('Write `hash`, an `Entry { char key[16]; int best; struct Entry *next; }` and a fixed `Entry *table[16]`, plus `void record(const char *who, int secs)` that inserts or keeps the min', '', '', '#define NB 16\n\ntypedef struct Entry {\n    char key[16];\n    int best;\n    struct Entry *next;\n} Entry;\n\nstatic Entry *table[NB];\n\nunsigned long hash(const char *s) {\n    unsigned long h = 5381;\n    for (; *s; s++) h = h * 33 + (unsigned char)*s;\n    return h;\n}\n\nvoid record(const char *who, int secs) {\n    Entry **slot = &table[hash(who) % NB];\n    for (Entry *e = *slot; e; e = e->next) {\n        if (strcmp(e->key, who) == 0) {\n            if (secs < e->best) e->best = secs;\n            return;\n        }\n    }\n    Entry *e = malloc(sizeof *e);\n    if (!e) exit(1);\n    snprintf(e->key, sizeof e->key, "%s", who);\n    e->best = secs;\n    e->next = *slot;\n    *slot = e;\n}', '',
             [pattern('table', r'void\s+record\s*\(', 'Write record().')]),
        walk('Record five laps, then look up and print three drivers (write a `lookup` that returns the best or -1), and free everything', '', '', 'int lookup(const char *who) {\n    for (Entry *e = table[hash(who) % NB]; e; e = e->next) {\n        if (strcmp(e->key, who) == 0) return e->best;\n    }\n    return -1;\n}\n\n' + MAIN('record("Ava", 58);\nrecord("Sam", 57);\nrecord("Ava", 56);\nrecord("Lee", 60);\nrecord("Sam", 59);\nconst char *who[] = {"Ava", "Sam", "Lee"};\nfor (int i = 0; i < 3; i++) printf("%s %d\\n", who[i], lookup(who[i]));\nfor (int b = 0; b < NB; b++) {\n    Entry *e = table[b];\n    while (e) {\n        Entry *n = e->next;\n        free(e);\n        e = n;\n    }\n}'), '',
             [out('hash', 'Ava 56\nSam 57\nLee 60')]),
    ], start=head('stdio.h', 'stdlib.h', 'string.h')),
    assignment('Count words', '''
        Using a fixed array of 8 buckets with chaining, count `"rx7 s13 rx7 fd rx7"` (split with `strtok`). Print `rx7 3`.
    ''', ['Prints `rx7 3`'],
        prog('typedef struct W {\n    char key[8];\n    int count;\n    struct W *next;\n} W;\n\nstatic W *buckets[8];\n\nunsigned long hash(const char *s) {\n    unsigned long h = 5381;\n    for (; *s; s++) h = h * 33 + (unsigned char)*s;\n    return h;\n}\n\nvoid add(const char *k) {\n    W **slot = &buckets[hash(k) % 8];\n    for (W *w = *slot; w; w = w->next) {\n        if (strcmp(w->key, k) == 0) {\n            w->count++;\n            return;\n        }\n    }\n    W *w = calloc(1, sizeof *w);\n    if (!w) exit(1);\n    snprintf(w->key, sizeof w->key, "%s", k);\n    w->count = 1;\n    w->next = *slot;\n    *slot = w;\n}\n\nint count(const char *k) {\n    for (W *w = buckets[hash(k) % 8]; w; w = w->next) {\n        if (strcmp(w->key, k) == 0) return w->count;\n    }\n    return 0;\n}\n\n' + MAIN('char text[] = "rx7 s13 rx7 fd rx7";\nfor (char *t = strtok(text, " "); t; t = strtok(NULL, " ")) add(t);\nprintf("rx7 %d\\n", count("rx7"));\nfor (int b = 0; b < 8; b++) {\n    W *w = buckets[b];\n    while (w) {\n        W *n = w->next;\n        free(w);\n        w = n;\n    }\n}'), ('stdio.h', 'stdlib.h', 'string.h')), ['c.hash-table', 'c.strings'],
        [out('Prints `rx7 3`', 'rx7 3')], ['Same shape as record().']),
], [('How does a hash table find a key quickly?', 'It hashes the key to a bucket index.')])

lesson(3, 'Binary search trees', 15, ['c.trees'], [
    teach('Sorted and searchable', '''
        In a **BST**, each node's left subtree holds smaller keys and the right subtree larger ones:

        ```c
        typedef struct Tree { int key; struct Tree *left, *right; } Tree;
        ```

        Search, insert and delete are O(height): O(log n) when balanced, O(n) if keys arrive sorted (real libraries use self-balancing red-black or AVL trees). An **in-order** walk (left, node, right) visits keys in sorted order.
    '''),
    cread('Insert and in-order walk', [
        line('Tree *t = NULL;', ''),
        line('int keys[] = {58, 61, 57, 59, 56};', ''),
        line('for (int i = 0; i < 5; i++) t = insert(t, keys[i]);', ''),
        line('walk(t); printf("\\n");', ''),
        line('destroy(t);', '', ('What prints?', ['`56 57 58 59 61`', '`58 61 57 59 56`'], 0, '')),
    ], output='56 57 58 59 61', inc=('stdio.h', 'stdlib.h'),
       pre=[line('typedef struct Tree { int key; struct Tree *left, *right; } Tree;', ''),
            line('Tree *insert(Tree *t, int k) { if (!t) { t = calloc(1, sizeof *t); if (!t) exit(1); t->key = k; } else if (k < t->key) t->left = insert(t->left, k); else t->right = insert(t->right, k); return t; }', ''),
            line('void walk(const Tree *t) { if (!t) return; walk(t->left); printf("%d ", t->key); walk(t->right); }', 'In-order: sorted.'),
            line('void destroy(Tree *t) { if (!t) return; destroy(t->left); destroy(t->right); free(t); }', 'Post-order: children before parent.')]),
    teach('Height', '''
        Height = longest path from the root. Sorted input makes a "stick" (height n). Balancing keeps height ≈ log₂ n: about 20 for a million keys.
    '''),
    cread('Height of a stick', [
        line('Tree *t = NULL;', ''),
        line('for (int k = 1; k <= 5; k++) t = insert(t, k);', 'Sorted input.'),
        line('printf("%d\\n", height(t));', ''),
        line('destroy(t);', '', ('What prints?', ['`5`', '`3`'], 0, '')),
    ], output='5', inc=('stdio.h', 'stdlib.h'),
       pre=[line('typedef struct Tree { int key; struct Tree *left, *right; } Tree;', ''),
            line('Tree *insert(Tree *t, int k) { if (!t) { t = calloc(1, sizeof *t); if (!t) exit(1); t->key = k; } else if (k < t->key) t->left = insert(t->left, k); else t->right = insert(t->right, k); return t; }', ''),
            line('int height(const Tree *t) { if (!t) return 0; int l = height(t->left), r = height(t->right); return 1 + (l > r ? l : r); }', ''),
            line('void destroy(Tree *t) { if (!t) return; destroy(t->left); destroy(t->right); free(t); }', '')]),
    quiz(
        ('In-order traversal of a BST gives...', ['keys in sorted order', 'insertion order'], 0, ''),
        ('Worst-case height of an unbalanced BST?', ['n (a stick)', 'log n'], 0, ''),
    ),
    typealong('Search tree', '''
        ```
        sorted: 56 57 58 59 61
        has 59: 1, has 60: 0
        ```
    ''', ['c.trees', 'c.malloc', 'c.functions'], [
        walk('Write `Tree`, `insert`, `contains` (iterative), `walk` and `destroy`', '', '', 'typedef struct Tree {\n    int key;\n    struct Tree *left, *right;\n} Tree;\n\nTree *insert(Tree *t, int k) {\n    if (!t) {\n        t = calloc(1, sizeof *t);\n        if (!t) exit(1);\n        t->key = k;\n    } else if (k < t->key) {\n        t->left = insert(t->left, k);\n    } else {\n        t->right = insert(t->right, k);\n    }\n    return t;\n}\n\nint contains(const Tree *t, int k) {\n    while (t) {\n        if (k == t->key) return 1;\n        t = k < t->key ? t->left : t->right;\n    }\n    return 0;\n}\n\nvoid walk(const Tree *t) {\n    if (!t) return;\n    walk(t->left);\n    printf(" %d", t->key);\n    walk(t->right);\n}\n\nvoid destroy(Tree *t) {\n    if (!t) return;\n    destroy(t->left);\n    destroy(t->right);\n    free(t);\n}', '',
             [pattern('contains', r'int\s+contains\s*\(', 'Write contains.')]),
        walk('Insert five laps, print sorted, test two keys, destroy', '', '', MAIN('Tree *t = NULL;\nint keys[] = {58, 61, 57, 59, 56};\nfor (int i = 0; i < 5; i++) t = insert(t, keys[i]);\nprintf("sorted:");\nwalk(t);\nprintf("\\nhas 59: %d, has 60: %d\\n", contains(t, 59), contains(t, 60));\ndestroy(t);'), '',
             [out('tree', 'sorted: 56 57 58 59 61\nhas 59: 1, has 60: 0')]),
    ], start=head('stdio.h', 'stdlib.h')),
    assignment('Minimum key', '''
        Using the same `Tree`/`insert`/`destroy`, write `int min_key(const Tree *t)` (walk left) and print it for keys `{58, 61, 57, 59, 56}`.
    ''', ['Prints `56`'],
        prog('typedef struct Tree {\n    int key;\n    struct Tree *left, *right;\n} Tree;\n\nTree *insert(Tree *t, int k) {\n    if (!t) {\n        t = calloc(1, sizeof *t);\n        if (!t) exit(1);\n        t->key = k;\n    } else if (k < t->key) {\n        t->left = insert(t->left, k);\n    } else {\n        t->right = insert(t->right, k);\n    }\n    return t;\n}\n\nint min_key(const Tree *t) {\n    while (t->left) t = t->left;\n    return t->key;\n}\n\nvoid destroy(Tree *t) {\n    if (!t) return;\n    destroy(t->left);\n    destroy(t->right);\n    free(t);\n}\n\n' + MAIN('Tree *t = NULL;\nint keys[] = {58, 61, 57, 59, 56};\nfor (int i = 0; i < 5; i++) t = insert(t, keys[i]);\nprintf("%d\\n", min_key(t));\ndestroy(t);'), ('stdio.h', 'stdlib.h')), ['c.trees'],
        [out('Prints `56`', '56')], ['The leftmost node.']),
], [('Why must a BST stay balanced?', 'To keep operations O(log n) instead of O(n).')])
