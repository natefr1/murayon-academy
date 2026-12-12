# Interview Module 15: system design.
MOD[0] = 'int-m15'

CONCEPTS.update({
    'int.sd-estimate': 'back-of-the-envelope estimates',
    'int.sd-components': 'core components: load balancers, caches, queues, databases',
    'int.sd-scale': 'scaling: sharding, replication, consistency',
})

lesson(1, 'Estimates', 15, ['int.sd-estimate'], [
    teach('Numbers drive the design', '''
        System design interviews start with requirements, then **estimates**:

        - requests per second = daily actions ÷ 86,400 (≈ 100,000 s/day), × peak factor
        - storage = items per day × size × retention
        - bandwidth = requests/s × response size

        Round aggressively; the order of magnitude decides whether one server or a cluster is needed.
    '''),
    sread('QPS', [
        line('daily_users, actions = 10_000_000, 20', ''),
        line('avg_qps = daily_users * actions / 86_400', ''),
        line('print(round(avg_qps), "avg QPS,", round(avg_qps * 3), "peak")', 'Peak ≈ 3× average.', ('Roughly what average?', ['~2300', '~230'], 0, '')),
    ], output='2315 avg QPS, 6944 peak'),
    teach('Storage', '''
        Telemetry from 10,000 cars, one 200-byte reading per second each, kept for a year: estimate before choosing a database.
    '''),
    sread('Storage per year', [
        line('cars, bytes_per_s = 10_000, 200', ''),
        line('per_year = cars * bytes_per_s * 86_400 * 365', ''),
        line('print(round(per_year / 1e12, 1), "TB/year")', '', ('Order of magnitude?', ['Tens of TB', 'Gigabytes'], 0, '')),
    ], output='63.1 TB/year'),
    quiz(
        ('Seconds in a day (rounded for estimates)?', ['~100,000', '~10,000'], 0, ''),
        ('Why estimate first?', ['Scale decides the architecture', 'Interviewers like maths'], 0, ''),
    ),
    typealong('URL shortener estimates', '''
        ```
        writes/s: 116
        reads/s: 11574
        storage 5 years: 9.1 TB
        ```
    ''', ['int.sd-estimate'], [
        walk('Writes per second for 10M new links a day', '', '', 'new_per_day = 10_000_000\nwrites = new_per_day / 86_400\nprint("writes/s:", round(writes))', '', [out('writes', 'writes/s: 116')]),
        walk('Reads at 100:1, and storage at 500 bytes per link for 5 years', '', '', 'print("reads/s:", round(writes * 100))\nstorage = new_per_day * 365 * 5 * 500\nprint("storage 5 years:", round(storage / 1e12, 1), "TB")', '', [out('estimates', 'writes/s: 116\nreads/s: 11574\nstorage 5 years: 9.1 TB')]),
    ]),
    assignment('Bandwidth', '''
        5,000 requests/s at 20 KB each: print the outgoing bandwidth in MB/s: `100.0`.
    ''', ['Prints `100.0`'],
        'print(5000 * 20 / 1000)', ['int.sd-estimate'],
        [out('Prints `100.0`', '100.0')], ['KB/s ÷ 1000.']),
], [('How do you estimate average QPS?', 'Daily requests divided by ~86,400 seconds.')])

lesson(2, 'Building blocks', 15, ['int.sd-components'], [
    teach('The standard toolbox', '''
        | block | solves |
        |---|---|
        | load balancer | spread traffic over servers |
        | cache (Redis) | fast reads of hot data |
        | database (SQL/NoSQL) | durable storage |
        | message queue | decouple slow work, absorb spikes |
        | CDN | serve static files near users |
        | object storage (S3) | images, video, backups |

        Explain **why** each box is there and what happens when it fails.
    '''),
    sread('Round-robin load balancing', [
        line('servers = ["s1", "s2", "s3"]', ''),
        line('print([servers[i % len(servers)] for i in range(7)])', '', ('Which server gets request 7?', ['s1', 's3'], 0, '')),
    ], output="['s1', 's2', 's3', 's1', 's2', 's3', 's1']"),
    teach('Cache-aside', '''
        Read: check the cache; on a miss load from the database and store it in the cache. Write: update the database, then invalidate the cache key.
    '''),
    sread('Cache-aside', [
        line('db = {"rx7": 255}', ''),
        line('cache, db_reads = {}, 0', ''),
        line('def get(k):', ''),
        line('    global db_reads', ''),
        line('    if k not in cache: db_reads += 1; cache[k] = db[k]', ''),
        line('    return cache[k]', ''),
        line('for _ in range(5): get("rx7")', ''),
        line('print("db reads:", db_reads)', '', ('How many?', ['1', '5'], 0, '')),
    ], output='db reads: 1'),
    quiz(
        ('What does a message queue buy you?', ['Decoupling and absorbing spikes', 'Faster reads'], 0, ''),
        ('Cache-aside on write?', ['Update the DB, invalidate the cache', 'Write only the cache'], 0, ''),
    ),
    typealong('Queue-based order processing', '''
        ```
        accepted 3 orders instantly
        worker processed A1
        worker processed A2
        worker processed A3
        ```
    ''', ['int.sd-components'], [
        walk('The web tier only enqueues orders', '', '', 'from collections import deque\nqueue = deque()\nfor order in ["A1", "A2", "A3"]:\n    queue.append(order)\nprint("accepted", len(queue), "orders instantly")', '', [out('enqueue', 'accepted 3 orders instantly')]),
        walk('A worker drains the queue', '', '', 'while queue:\n    print("worker processed", queue.popleft())', '', [out('worker', 'accepted 3 orders instantly\nworker processed A1\nworker processed A2\nworker processed A3')]),
    ]),
    assignment('Least connections', '''
        Route a new request to the server with the fewest active connections in `{"s1": 4, "s2": 1, "s3": 3}` and print it: `s2`.
    ''', ['Prints `s2`'],
        'active = {"s1": 4, "s2": 1, "s3": 3}\nprint(min(active, key=active.get))', ['int.sd-components'],
        [out('Prints `s2`', 's2')], ['min with a key.']),
], [('Why put a cache in front of a database?', 'To serve hot reads fast and reduce database load.')])

lesson(3, 'Scaling data', 15, ['int.sd-scale'], [
    teach('When one database isn\'t enough', '''
        - **Replication**: copies of the data; read replicas spread reads; failover if the primary dies.
        - **Sharding**: split data by a key (user id) across databases; each shard holds a slice.
        - **Consistent hashing**: adding a shard moves only a small fraction of keys.
        - **CAP**: during a network partition, choose consistency or availability.
    '''),
    sread('Hash sharding', [
        line('import zlib', ''),
        line('def shard(user, n): return zlib.crc32(user.encode()) % n', 'A stable hash (Python\'s hash() changes per run).'),
        line('users = ["ava", "sam", "leo", "mia"]', ''),
        line('print({u: shard(u, 4) for u in users} == {u: shard(u, 4) for u in users})', 'Same user, same shard every time.', ('Stable?', ['Yes', 'No'], 0, '')),
    ], output='True'),
    teach('Resharding pain', '''
        With `hash % n`, changing n moves most keys. Consistent hashing places shards on a ring so only neighbours' keys move.
    '''),
    sread('How many keys move', [
        line('import zlib', ''),
        line('keys = [f"user{i}" for i in range(1000)]', ''),
        line('moved = sum(zlib.crc32(k.encode()) % 4 != zlib.crc32(k.encode()) % 5 for k in keys)', ''),
        line('print(moved > 700)', 'Going from 4 to 5 shards with modulo.', ('Do most keys move?', ['Yes', 'No'], 0, '')),
    ], output='True'),
    quiz(
        ('Read replicas help with?', ['Spreading read load', 'Spreading writes'], 0, ''),
        ('Why consistent hashing?', ['Adding a shard moves few keys', 'It encrypts data'], 0, ''),
    ),
    typealong('Consistent hash ring', '''
        ```
        keys moved when adding a 4th shard: under 40%: True
        ```
    ''', ['int.sd-scale'], [
        walk('A ring of shard positions with virtual nodes, and a lookup', '', '', 'import bisect, zlib\n\ndef h(s):\n    return zlib.crc32(s.encode())\n\ndef ring(shards, vnodes=50):\n    return sorted((h(f"{s}#{i}"), s) for s in shards for i in range(vnodes))\n\ndef lookup(r, key):\n    i = bisect.bisect(r, (h(key), ""))\n    return r[i % len(r)][1]', 'Each key goes to the next shard clockwise.', [pattern('ring', r'def\s+lookup', 'Define lookup.')]),
        walk('Measure how many keys move when a shard is added', '', '', 'keys = [f"user{i}" for i in range(2000)]\nr3 = ring(["a", "b", "c"])\nr4 = ring(["a", "b", "c", "d"])\nmoved = sum(lookup(r3, k) != lookup(r4, k) for k in keys) / len(keys)\nprint("keys moved when adding a 4th shard: under 40%:", moved < 0.4)', 'Ideally about 1/4 of keys move.', [out('ring', 'keys moved when adding a 4th shard: under 40%: True')]),
    ]),
    assignment('Replica reads', '''
        Send 6 reads round-robin across replicas `["r1", "r2"]` and print how many each received: `{'r1': 3, 'r2': 3}`.
    ''', ["Prints `{'r1': 3, 'r2': 3}`"],
        'replicas = ["r1", "r2"]\ncounts = {r: 0 for r in replicas}\nfor i in range(6):\n    counts[replicas[i % 2]] += 1\nprint(counts)', ['int.sd-scale'],
        [out("Prints `{'r1': 3, 'r2': 3}`", "{'r1': 3, 'r2': 3}")], ['i % 2.']),
], [('Sharding vs replication?', 'Sharding splits data across nodes; replication copies it.')])
