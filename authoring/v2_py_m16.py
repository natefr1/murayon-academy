# Python Module 16: AI engineering. Executed inside v2_python.py. Runs offline.
MOD[0] = 'py-m16'
NP = ('numpy',)

CONCEPTS.update({
    'py.llm-api': 'calling an LLM API: messages in, text out',
    'py.structured': 'structured output: JSON from a model, validated',
    'py.embeddings': 'embeddings and cosine similarity',
    'py.semantic-search': 'semantic search: ranking by similarity',
    'py.rag': 'retrieval-augmented generation (RAG)',
    'py.evals': 'evaluating AI systems with test sets',
    'py.local-model': 'training a small model locally',
})

FAKE_LLM = ('# --- provided: a stand-in for a real model API (works offline) ---\n'
            'def fake_api(request):\n'
            '    question = request["messages"][-1]["content"]\n'
            '    return {"content": [{"type": "text", "text": "Answer: " + question.upper()}], "usage": {"input_tokens": len(question.split()), "output_tokens": 3}}\n'
            '# --- your code below ---\n')

# ---------------------------------------------------------------- 1
lesson(1, 'Calling a language model', 15, ['py.llm-api'], [
    teach('Messages in, text out', '''
        LLM APIs (like Claude's) take a list of **messages** and return the model's reply. A request is just JSON:

        ```python
        request = {
            "model": "claude-sonnet-5-5",
            "max_tokens": 300,
            "messages": [{"role": "user", "content": "Explain boost pressure"}],
        }
        ```

        `role` is `"user"` or `"assistant"`; the list is the conversation so far.
    '''),
    read('Reading a reply', [
        line('reply = {"content": [{"type": "text", "text": "Boost is extra intake pressure."}], "usage": {"input_tokens": 4, "output_tokens": 6}}', 'The shape of a typical response.'),
        line('print(reply["content"][0]["text"])', 'The text is inside a list of content blocks.'),
        line('print(reply["usage"]["output_tokens"])', 'Tokens ≈ word pieces; you pay per token.', ('What does this show?', ['`6`', '`4`'], 0, '')),
    ], output='Boost is extra intake pressure.\n6'),
    teach('Using the real SDK', '''
        With the official SDK (`pip install anthropic`) and an API key in the environment variable `ANTHROPIC_API_KEY`:

        ```python
        import anthropic
        client = anthropic.Anthropic()
        msg = client.messages.create(model=..., max_tokens=300, messages=[...])
        print(msg.content[0].text)
        ```

        Never hard-code keys. In these lessons a provided stand-in function plays the API, so everything runs offline.
    '''),
    read('A multi-turn conversation', [
        line('history = [{"role": "user", "content": "Best JDM engine?"}]', ''),
        line('history.append({"role": "assistant", "content": "Many pick the 2JZ."})', 'The model\'s earlier reply.'),
        line('history.append({"role": "user", "content": "Why?"})', 'The follow-up; the model sees everything above.'),
        line('print(len(history), history[-1]["role"])', '', ('What does this show?', ['`3 user`', '`1 user`'], 0, '')),
    ], output='3 user'),
    quiz(
        ('What are the two message roles?', ['user and assistant', 'input and output'], 0, ''),
        ('Where should an API key live?', ['In the code', 'In an environment variable'], 1, ''),
    ),
    {'type': 'type', 'title': 'Ask the model', 'goal': d('''
        A stand-in `fake_api(request)` is provided at the top. We'll build a proper request, call it, and read the reply:

        ```
        Answer: WHAT IS BOOST
        tokens in: 3
        ```
    '''), 'file': 'main.py', 'start': FAKE_LLM, 'uses': ['py.llm-api', 'py.dict', 'py.list', 'py.def', 'py.return', 'py.fstring', 'py.print', 'py.string'], 'steps': [
        bwalk('Define `ask(question)` that builds a request with `model` `"claude-sonnet-5-5"`, `max_tokens` `300`, and one user message, then returns `fake_api(request)`', '', '',
              'def ask(question):\n    request = {\n        "model": "claude-sonnet-5-5",\n        "max_tokens": 300,\n        "messages": [{"role": "user", "content": question}],\n    }\n    return fake_api(request)', '',
              [probe('ask', 'ask("hi")["content"][0]["text"]', "'Answer: HI'", 'Build the request and call `fake_api`.')]),
        bwalk('Store `ask("what is boost")` in `reply`; show its text', '', '', 'reply = ask("what is boost")\nprint(reply["content"][0]["text"])', '', [out('text', 'Answer: WHAT IS BOOST')]),
        bwalk('Show `tokens in: N` from `reply["usage"]`', '', '', 'print(f"tokens in: {reply[\'usage\'][\'input_tokens\']}")', '', [out('both', 'Answer: WHAT IS BOOST\ntokens in: 3')]),
    ]},
    {**assignment('Second question', '''
        Using the provided `fake_api`, define `ask(question)` exactly like the walkthrough. Show the text of `ask("rotary or piston")`.
    ''', ['Shows `Answer: ROTARY OR PISTON`', 'Sends a messages list with a user role'],
        FAKE_LLM + 'def ask(question):\n    request = {\n        "model": "claude-sonnet-5-5",\n        "max_tokens": 300,\n        "messages": [{"role": "user", "content": question}],\n    }\n    return fake_api(request)\nprint(ask("rotary or piston")["content"][0]["text"])',
        ['py.llm-api', 'py.dict', 'py.list', 'py.def', 'py.return', 'py.print', 'py.string'],
        [out('Shows `Answer: ROTARY OR PISTON`', 'Answer: ROTARY OR PISTON'), pattern('Sends a messages list with a user role', r'"role"\s*:\s*"user"', 'Include `{"role": "user", "content": question}`.')],
        ['Same `ask` as the walkthrough.']), 'start': FAKE_LLM},
], [('What does an LLM API take and return?', 'A list of messages in; content blocks of text out.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Structured output', 15, ['py.structured'], [
    teach('Asking for JSON', '''
        Programs need data, not prose. Ask the model for **JSON only**, describe the exact shape, then parse and **validate** it:

        ```python
        prompt = 'Reply with JSON only: {"car": str, "hp": int}'
        data = json.loads(reply_text)
        ```

        Models occasionally break the format, so never trust the reply blindly.
    '''),
    read('Parsing a reply', [
        line('import json', ''),
        line('reply_text = \'{"car": "Supra", "hp": 320}\'', 'What the model returned.'),
        line('data = json.loads(reply_text)', ''),
        line('print(data["hp"] > 300)', '', ('What does this show?', ['`True`', '`False`'], 0, '')),
    ], output='True'),
    teach('Validate and fall back', '''
        Wrap parsing in `try`, check the keys and types, and return a clear failure instead of crashing:

        ```python
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            return None
        ```

        A Pydantic model (Module 14) is ideal for this: `Car.model_validate_json(text)` parses and validates in one step.
    '''),
    read('Rejecting bad output', [
        line('import json', ''),
        line('def parse(text):', ''),
        line('    try:', ''),
        line('        data = json.loads(text)', ''),
        line('    except json.JSONDecodeError:', ''),
        line('        return None', ''),
        line('    if not isinstance(data.get("hp"), int):', '`.get` returns None instead of raising if missing.'),
        line('        return None', ''),
        line('    return data', ''),
        line('print(parse(\'Sure! {"hp": 300}\'), parse(\'{"hp": "lots"}\'))', '', ('What does this show?', ['`None None`', "`{'hp': 300} None`"], 0, 'The first isn\'t pure JSON; the second has the wrong type.')),
    ], output='None None'),
    quiz(
        ('Why validate a model\'s JSON?', ['It is always perfect', 'Models sometimes break the format or types'], 1, ''),
        ('What does `dict.get(key)` return if the key is missing?', ['An error', '`None`'], 1, ''),
    ),
    typealong('Extract car specs', '''
        We'll write a validating parser for model replies and use it on three replies:

        ```
        {'car': 'RX-7', 'hp': 255}
        None
        None
        ```
    ''', ['py.structured', 'py.json', 'py.try', 'py.except-type', 'py.isinstance', 'py.logic', 'py.for-list', 'py.def', 'py.return', 'py.if', 'py.print'], [
        bwalk('Import `json`; define `parse_spec(text)` returning the dict if it is valid JSON with a str `car` and an int `hp`, else `None`', '', '',
              'import json\ndef parse_spec(text):\n    try:\n        data = json.loads(text)\n    except json.JSONDecodeError:\n        return None\n    if not isinstance(data.get("car"), str) or not isinstance(data.get("hp"), int):\n        return None\n    return data', '',
              [probe('parse', '(parse_spec(\'{"car": "a", "hp": 1}\'), parse_spec("x"))', "({'car': 'a', 'hp': 1}, None)", 'Define `parse_spec` as described.')]),
        bwalk('Show `parse_spec` of each reply: `\'{"car": "RX-7", "hp": 255}\'`, `\'{"car": "S13"}\'`, `\'Here you go: {}\'`', '', '',
              'for reply in [\'{"car": "RX-7", "hp": 255}\', \'{"car": "S13"}\', \'Here you go: {}\']:\n    print(parse_spec(reply))', '',
              [out('parsed', "{'car': 'RX-7', 'hp': 255}\nNone\nNone")]),
    ]),
    assignment('Parse a lap report', '''
        Import `json`. Define `parse_lap(text)` returning the dict if it is valid JSON with a str `driver` and an int `secs`, else `None`. Show `parse_lap('{"driver": "Ava", "secs": 58}')` and `parse_lap('{"driver": "Ava", "secs": "fast"}')`.
    ''', ["Shows `{'driver': 'Ava', 'secs': 58}` then `None`"],
        'import json\ndef parse_lap(text):\n    try:\n        data = json.loads(text)\n    except json.JSONDecodeError:\n        return None\n    if not isinstance(data.get("driver"), str) or not isinstance(data.get("secs"), int):\n        return None\n    return data\nprint(parse_lap(\'{"driver": "Ava", "secs": 58}\'))\nprint(parse_lap(\'{"driver": "Ava", "secs": "fast"}\'))',
        ['py.structured', 'py.json', 'py.try', 'py.except-type', 'py.isinstance', 'py.logic', 'py.def', 'py.return', 'py.if', 'py.print'],
        [out("Shows `{'driver': 'Ava', 'secs': 58}` then `None`", "{'driver': 'Ava', 'secs': 58}\nNone")],
        ['Same shape as `parse_spec`.']),
], [('How do you safely use JSON from a model?', 'Parse in try/except, then validate keys and types.')])

# ---------------------------------------------------------------- 3
lesson(3, 'Embeddings', 15, ['py.embeddings'], [
    teach('Meaning as numbers', '''
        An **embedding** turns text into a vector (a list of numbers) so that texts with similar **meaning** get similar vectors. Embedding models produce hundreds of dimensions; we'll use tiny 3-number ones to see the idea.

        Closeness is measured with **cosine similarity**: 1 means same direction, 0 unrelated.

        `cos = (a · b) / (|a| × |b|)`
    '''),
    read('Cosine with NumPy', [
        line('import numpy as np', ''),
        line('def cosine(a, b):', ''),
        line('    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))', '`@` is the dot product; `norm` is the length.'),
        line('turbo = np.array([0.9, 0.1, 0.0])', 'Pretend dimensions: [engine, tires, paint].'),
        line('boost = np.array([0.8, 0.2, 0.1])', ''),
        line('paint = np.array([0.0, 0.1, 0.9])', ''),
        line('print(round(cosine(turbo, boost), 2), round(cosine(turbo, paint), 2))', '', ('Which pair is closer in meaning?', ['turbo/boost', 'turbo/paint'], 0, '')),
    ], output='0.98 0.01'),
    teach('Why it matters', '''
        Embeddings power **semantic search** ("find notes about overheating" matches "coolant temp too high"), recommendations, clustering and RAG.

        In practice you call an embedding API or a local model, store the vectors, and compare them with cosine similarity, exactly the maths you just saw.
    '''),
    read('Normalised vectors', [
        line('import numpy as np', ''),
        line('v = np.array([3.0, 4.0])', ''),
        line('unit = v / np.linalg.norm(v)', 'Length 1: a "normalised" vector.'),
        line('print(unit.tolist(), float(np.linalg.norm(unit)))', 'For unit vectors, cosine is just the dot product.', ('What is the length shown?', ['`1.0`', '`5.0`'], 0, '')),
    ], output='[0.6, 0.8] 1.0'),
    quiz(
        ('What does an embedding represent?', ['Spelling', 'Meaning as a vector of numbers'], 1, ''),
        ('Cosine similarity of 1 means...', ['Opposite', 'Same direction (very similar)'], 1, ''),
    ),
    typealong('Closest topic', '''
        We'll find which topic vector is closest to a question vector:

        ```
        cooling 0.99
        ```
    ''', ['py.embeddings', 'py.numpy', 'py.import', 'py.dict', 'py.for-list', 'py.def', 'py.return', 'py.if', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Import numpy; define `cosine(a, b)` as in the read-along', '', '',
              'import numpy as np\ndef cosine(a, b):\n    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))', '',
              [probe('cosine', 'round(cosine(np.array([1.0, 0.0]), np.array([1.0, 0.0])), 2)', '1.0', 'Define `cosine`.')]),
        bwalk('Store topics `{"cooling": [0.1, 0.9, 0.1], "tires": [0.8, 0.1, 0.2], "paint": [0.1, 0.1, 0.9]}` as arrays in `topics`, and `q = np.array([0.2, 0.8, 0.1])`', '', '',
              'topics = {"cooling": np.array([0.1, 0.9, 0.1]), "tires": np.array([0.8, 0.1, 0.2]), "paint": np.array([0.1, 0.1, 0.9])}\nq = np.array([0.2, 0.8, 0.1])', '',
              [probe('topics', 'sorted(topics)', "['cooling', 'paint', 'tires']", 'Create the topics and q.')]),
        bwalk('Find the topic with the highest cosine to `q`; show its name and score (2 decimals)', '', '`max(topics, key=lambda t: cosine(topics[t], q))`',
              'best = max(topics, key=lambda t: cosine(topics[t], q))\nprint(f"{best} {cosine(topics[best], q):.2f}")', '', [out('best', 'cooling 0.99')]),
    ]),
    assignment('Most similar car', '''
        Define `cosine`. With `cars = {"RX-7": [0.9, 0.2], "Prius": [0.1, 0.9]}` (as arrays) and `q = np.array([0.8, 0.3])`, show the name of the most similar car.
    ''', ['Shows `RX-7`', 'Uses cosine similarity'],
        'import numpy as np\ndef cosine(a, b):\n    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))\ncars = {"RX-7": np.array([0.9, 0.2]), "Prius": np.array([0.1, 0.9])}\nq = np.array([0.8, 0.3])\nprint(max(cars, key=lambda c: cosine(cars[c], q)))',
        ['py.embeddings', 'py.numpy', 'py.import', 'py.dict', 'py.def', 'py.return', 'py.print', 'py.string'],
        [out('Shows `RX-7`', 'RX-7'), pattern('Uses cosine similarity', r'np\.linalg\.norm\(', 'Compute cosine with `np.linalg.norm`.')],
        ['`max(..., key=lambda ...)` picks the best.']),
], [('How is embedding similarity measured?', 'Cosine similarity: dot product over the product of lengths.')], NP)

# ---------------------------------------------------------------- 4
lesson(4, 'Semantic search', 18, ['py.semantic-search'], [
    teach('Search by meaning', '''
        Semantic search: embed every document once, embed the query, rank documents by cosine similarity, return the top few.

        We'll make a simple embedding ourselves: a **bag of words**, which counts how often each vocabulary word appears. Real embedding models capture meaning far better, but the search code is identical.
    '''),
    read('Bag-of-words vectors', [
        line('import numpy as np', ''),
        line('vocab = ["coolant", "temp", "tire", "pressure"]', ''),
        line('def embed(text):', ''),
        line('    words = text.lower().split()', ''),
        line('    return np.array([words.count(w) for w in vocab], dtype=float)', 'One count per vocabulary word.'),
        line('print(embed("Coolant temp high temp warning").tolist())', '', ('What does this show?', ['`[1.0, 2.0, 0.0, 0.0]`', '`[1.0, 1.0, 0.0, 0.0]`'], 0, '"temp" appears twice.')),
    ], output='[1.0, 2.0, 0.0, 0.0]'),
    teach('Ranking all documents at once', '''
        Stack document vectors into a matrix (one row per doc). After normalising rows, **one matrix multiply** gives every similarity at once:

        ```python
        scores = docs_norm @ q_norm
        order = np.argsort(-scores)
        ```

        `argsort` gives the indices that would sort the array; negating sorts highest first.
    '''),
    read('argsort for ranking', [
        line('import numpy as np', ''),
        line('scores = np.array([0.2, 0.9, 0.5])', ''),
        line('print(np.argsort(-scores).tolist())', 'Indices, best first.', ('What does this show?', ['`[1, 2, 0]`', '`[0, 2, 1]`'], 0, '')),
    ], output='[1, 2, 0]'),
    quiz(
        ('What does semantic search rank by?', ['Exact word match only', 'Similarity of embeddings'], 1, ''),
        ('What does `np.argsort(-scores)` give?', ['Sorted scores', 'Indices from highest to lowest score'], 1, ''),
    ),
    typealong('Search the setup notes', '''
        We'll index a few garage notes and search them:

        ```
        ['coolant temp spikes on track', 'new coolant and thermostat']
        ```
    ''', ['py.semantic-search', 'py.embeddings', 'py.numpy', 'py.comprehension', 'py.slice', 'py.split', 'py.import', 'py.def', 'py.return', 'py.print', 'py.string'], [
        bwalk('Import numpy; set `vocab = ["coolant", "temp", "tire", "pressure", "thermostat", "track"]`; define `embed(text)` (bag of words)', '', '',
              'import numpy as np\nvocab = ["coolant", "temp", "tire", "pressure", "thermostat", "track"]\ndef embed(text):\n    words = text.lower().split()\n    return np.array([words.count(w) for w in vocab], dtype=float)', '',
              [probe('embed', 'embed("tire tire").tolist()', '[0.0, 0.0, 2.0, 0.0, 0.0, 0.0]', 'Define `embed`.')]),
        bwalk('Store notes `["coolant temp spikes on track", "tire pressure low", "new coolant and thermostat"]`; build matrix `M` of their embeddings, with each row normalised', '`keepdims=True` keeps the shape so division works row by row.', '',
              'notes = ["coolant temp spikes on track", "tire pressure low", "new coolant and thermostat"]\nM = np.array([embed(n) for n in notes])\nM = M / np.linalg.norm(M, axis=1, keepdims=True)', '',
              [probe('M', 'M.shape', '(3, 6)', 'Build and normalise M.')]),
        bwalk('Define `search(query, k=2)`: embed and normalise the query, score with `M @ q`, return the top `k` notes', '', '',
              'def search(query, k=2):\n    q = embed(query)\n    q = q / np.linalg.norm(q)\n    order = np.argsort(-(M @ q))\n    return [notes[i] for i in order[:k]]', '',
              [probe('search', 'search("tire", 1)', "['tire pressure low']", 'Define `search` as described.')]),
        bwalk('Show `search("coolant temp")`', '', '', 'print(search("coolant temp"))', '', [out('results', "['coolant temp spikes on track', 'new coolant and thermostat']")]),
    ]),
    assignment('Search parts', '''
        With `vocab = ["engine", "brake", "pad", "turbo"]`, a bag-of-words `embed`, docs `["turbo engine kit", "brake pad set", "engine mount"]` normalised into `M`, and the same `search(query, k=2)`, show `search("brake pad", 1)`.
    ''', ["Shows `['brake pad set']`"],
        'import numpy as np\nvocab = ["engine", "brake", "pad", "turbo"]\ndef embed(text):\n    words = text.lower().split()\n    return np.array([words.count(w) for w in vocab], dtype=float)\ndocs = ["turbo engine kit", "brake pad set", "engine mount"]\nM = np.array([embed(d) for d in docs])\nM = M / np.linalg.norm(M, axis=1, keepdims=True)\ndef search(query, k=2):\n    q = embed(query)\n    q = q / np.linalg.norm(q)\n    order = np.argsort(-(M @ q))\n    return [docs[i] for i in order[:k]]\nprint(search("brake pad", 1))',
        ['py.semantic-search', 'py.embeddings', 'py.numpy', 'py.comprehension', 'py.slice', 'py.split', 'py.import', 'py.def', 'py.return', 'py.print', 'py.string'],
        [out("Shows `['brake pad set']`", "['brake pad set']")],
        ['Same pieces as the notes search.']),
], [('Steps of semantic search?', 'Embed docs, embed query, cosine-rank, return top k.')], NP)

# ---------------------------------------------------------------- 5
lesson(5, 'RAG: retrieval-augmented generation', 15, ['py.rag'], [
    teach('Giving the model your data', '''
        Models don't know your private notes. **RAG** fixes that:

        1. **Retrieve**: semantic-search your documents for the question.
        2. **Augment**: put the top results into the prompt as context.
        3. **Generate**: ask the model to answer *using only that context*.

        This grounds answers in real data and lets you cite sources.
    '''),
    read('Building the augmented prompt', [
        line('context = ["Car: RX-7 FC", "Redline: 7000 rpm"]', 'What retrieval found.'),
        line('question = "What is the redline?"', ''),
        line('prompt = "Use only this context:\\n" + "\\n".join(context) + "\\n\\nQuestion: " + question', ''),
        line('print(prompt.count("\\n"))', 'Just checking its structure.', ('How many line breaks?', ['`4`', '`2`'], 0, '')),
    ], output='4'),
    teach('Say "I don\'t know"', '''
        Tell the model what to do when the context lacks the answer: *"If the answer isn't in the context, say you don't know."* That one instruction cuts made-up answers dramatically.

        Also keep the retrieved chunks short and relevant: more context isn't always better.
    '''),
    read('Prompt template', [
        line('TEMPLATE = "Context:\\n{ctx}\\n\\nIf the answer is not in the context, reply: I don\'t know.\\nQuestion: {q}"', ''),
        line('print(TEMPLATE.format(ctx="Boost: 1.2 bar", q="Boost?").splitlines()[1])', '`.format` fills the `{}` slots.', ('What does this show?', ['`Boost: 1.2 bar`', '`Context:`'], 0, '')),
    ], output='Boost: 1.2 bar'),
    quiz(
        ('What are the three steps of RAG?', ['Retrieve, augment, generate', 'Read, analyse, guess'], 0, ''),
        ('Why include "say you don\'t know"?', ['Politeness', 'To stop the model inventing answers'], 1, ''),
    ),
    {'type': 'type', 'title': 'Garage assistant', 'goal': d('''
        A stand-in `fake_api` is provided. We'll retrieve the best matching note, build a grounded prompt and ask:

        ```
        ['RX-7 redline is 7000 rpm']
        True
        ```
    '''), 'file': 'main.py', 'start': FAKE_LLM, 'uses': ['py.rag', 'py.semantic-search', 'py.llm-api', 'py.split', 'py.in', 'py.comprehension', 'py.lambda', 'py.slice', 'py.def', 'py.return', 'py.print', 'py.string'], 'steps': [
        bwalk('Store notes `["RX-7 redline is 7000 rpm", "S13 uses an SR20", "Oil change every 3000 miles"]`; define `retrieve(q, k=1)` ranking notes by how many query words they share', 'A word-overlap score keeps this lesson simple; swap in embeddings for real use.', '',
              'notes = ["RX-7 redline is 7000 rpm", "S13 uses an SR20", "Oil change every 3000 miles"]\ndef retrieve(q, k=1):\n    words = set(q.lower().split())\n    ranked = sorted(notes, key=lambda n: -len(words & set(n.lower().split())))\n    return ranked[:k]', '`&` on sets gives the shared words.',
              [probe('retrieve', 'retrieve("sr20 s13")', "['S13 uses an SR20']", 'Define `retrieve` as described.')]),
        bwalk('Define `answer(q)`: retrieve context, build a prompt with the context, the "I don\'t know" rule and the question, call `fake_api`, and return `(context, text)`', '', '',
              'def answer(q):\n    ctx = retrieve(q)\n    prompt = "Context:\\n" + "\\n".join(ctx) + "\\n\\nIf the answer is not in the context, reply: I don\'t know.\\nQuestion: " + q\n    reply = fake_api({"model": "claude-sonnet-5-5", "max_tokens": 300, "messages": [{"role": "user", "content": prompt}]})\n    return ctx, reply["content"][0]["text"]', '',
              [probe('answer', 'answer("rx-7 redline")[0]', "['RX-7 redline is 7000 rpm']", 'Define `answer` as described.')]),
        bwalk('For `"what is the rx-7 redline"`, show the context, then whether `"7000"` appears in the reply text', '', '',
              'ctx, text = answer("what is the rx-7 redline")\nprint(ctx)\nprint("7000" in text)', '', [out('grounded', "['RX-7 redline is 7000 rpm']\nTrue")]),
    ]},
    {**assignment('Retrieve the oil note', '''
        Using the provided `fake_api` and the same `notes`, `retrieve` and `answer` from the walkthrough, show the context for `"when to change oil"`, then whether `"3000"` is in the reply text.
    ''', ["Shows `['Oil change every 3000 miles']` then `True`"],
        FAKE_LLM + 'notes = ["RX-7 redline is 7000 rpm", "S13 uses an SR20", "Oil change every 3000 miles"]\ndef retrieve(q, k=1):\n    words = set(q.lower().split())\n    ranked = sorted(notes, key=lambda n: -len(words & set(n.lower().split())))\n    return ranked[:k]\ndef answer(q):\n    ctx = retrieve(q)\n    prompt = "Context:\\n" + "\\n".join(ctx) + "\\n\\nIf the answer is not in the context, reply: I don\'t know.\\nQuestion: " + q\n    reply = fake_api({"model": "claude-sonnet-5-5", "max_tokens": 300, "messages": [{"role": "user", "content": prompt}]})\n    return ctx, reply["content"][0]["text"]\nctx, text = answer("when to change oil")\nprint(ctx)\nprint("3000" in text)',
        ['py.rag', 'py.semantic-search', 'py.llm-api', 'py.split', 'py.in', 'py.lambda', 'py.slice', 'py.def', 'py.return', 'py.print', 'py.string'],
        [out("Shows `['Oil change every 3000 miles']` then `True`", "['Oil change every 3000 miles']\nTrue")],
        ['The same functions as the walkthrough.']), 'start': FAKE_LLM},
], [('What is RAG?', 'Retrieve relevant documents, add them to the prompt, then generate an answer from them.')])

# ---------------------------------------------------------------- 6
lesson(6, 'Evaluating AI systems', 15, ['py.evals'], [
    teach('You can\'t improve what you don\'t measure', '''
        AI outputs vary, so "it looked right once" isn't testing. An **eval** runs your system on a fixed **test set** of inputs with known correct answers and scores it:

        ```python
        cases = [("coolant 120C", "overheat"), ("coolant 90C", "ok")]
        correct = sum(classify(x) == want for x, want in cases)
        print(correct / len(cases))
        ```

        Change a prompt? Re-run the eval and compare scores.
    '''),
    read('Accuracy', [
        line('def classify(text):', 'A simple rule-based "model".'),
        line('    return "overheat" if int(text.split()[1].rstrip("C")) > 105 else "ok"', ''),
        line('cases = [("coolant 120C", "overheat"), ("coolant 90C", "ok"), ("coolant 106C", "overheat")]', ''),
        line('print(sum(classify(x) == y for x, y in cases) / len(cases))', 'True counts as 1.', ('What does this show?', ['`1.0`', '`0.67`'], 0, '')),
    ], output='1.0'),
    teach('Look at the failures', '''
        A score tells you *how often*; the **failures** tell you *why*. Always print the cases the system got wrong.

        Keep the test set **fixed** and separate from the examples you tune on, otherwise you'll overfit and the score will lie.
    '''),
    read('Listing failures', [
        line('preds = {"a": "ok", "b": "ok"}', ''),
        line('truth = {"a": "ok", "b": "overheat"}', ''),
        line('print([k for k in truth if preds[k] != truth[k]])', '', ('What does this show?', ["`['b']`", '`[]`'], 0, '')),
    ], output="['b']"),
    quiz(
        ('What is an eval?', ['A model', 'Scoring a system on a fixed test set with known answers'], 1, ''),
        ('Why keep the test set separate from tuning examples?', ['Speed', 'Otherwise the score overstates real performance'], 1, ''),
    ),
    typealong('Eval a shift-advice bot', '''
        We'll evaluate a simple shift-advice function against a labelled test set:

        ```
        accuracy 0.75
        failures: [(6900, 'shift')]
        ```
    ''', ['py.evals', 'py.comprehension', 'py.genexpr', 'py.tuple', 'py.list', 'py.def', 'py.return', 'py.if', 'py.fstring', 'py.print', 'py.string'], [
        bwalk('Define `advise(rpm)` returning `"shift"` if `rpm >= 7000` else `"hold"`', '', '', 'def advise(rpm):\n    if rpm >= 7000:\n        return "shift"\n    return "hold"', '',
              [probe('advise', '(advise(7000), advise(10))', "('shift', 'hold')", 'Define `advise`.')]),
        bwalk('Store test set `cases = [(7500, "shift"), (5000, "hold"), (6900, "shift"), (7000, "shift")]`', 'The 6900 label says the driver wants an early shift; our rule will miss it.', '',
              'cases = [(7500, "shift"), (5000, "hold"), (6900, "shift"), (7000, "shift")]', '', [probe('cases', 'len(cases)', '4', 'Store the four cases.')]),
        bwalk('Show `accuracy` (2 decimals) and the list of failing cases', '', '',
              'acc = sum(advise(x) == y for x, y in cases) / len(cases)\nprint(f"accuracy {acc:.2f}")\nprint(f"failures: {[(x, y) for x, y in cases if advise(x) != y]}")', '',
              [out('eval', "accuracy 0.75\nfailures: [(6900, 'shift')]")]),
    ]),
    assignment('Eval a temperature labeller', '''
        Define `label(t)` returning `"hot"` if `t > 100` else `"ok"`. With cases `[(120, "hot"), (90, "ok"), (100, "hot"), (101, "hot")]`, show `accuracy` with 2 decimals and the failures list in the same format.
    ''', ["Shows `accuracy 0.75` then `failures: [(100, 'hot')]`"],
        'def label(t):\n    if t > 100:\n        return "hot"\n    return "ok"\ncases = [(120, "hot"), (90, "ok"), (100, "hot"), (101, "hot")]\nacc = sum(label(x) == y for x, y in cases) / len(cases)\nprint(f"accuracy {acc:.2f}")\nprint(f"failures: {[(x, y) for x, y in cases if label(x) != y]}")',
        ['py.evals', 'py.comprehension', 'py.genexpr', 'py.tuple', 'py.list', 'py.def', 'py.return', 'py.if', 'py.fstring', 'py.print', 'py.string'],
        [out("Shows `accuracy 0.75` then `failures: [(100, 'hot')]`", "accuracy 0.75\nfailures: [(100, 'hot')]")],
        ['Same lines as the walkthrough.']),
], [('Score or failures: which tells you why?', 'The failures.')])

# ---------------------------------------------------------------- 7
lesson(7, 'Training a small model locally', 18, ['py.local-model'], [
    teach('Learning from data', '''
        Machine learning finds a function from examples. The simplest model is a **line**: `y = w·x + b`. **Training** means finding the `w` and `b` that fit the data best.

        NumPy can solve that exactly with **least squares**:

        ```python
        X = np.column_stack([x, np.ones(len(x))])
        w, b = np.linalg.lstsq(X, y, rcond=None)[0]
        ```

        The column of ones lets the model learn `b`.
    '''),
    read('Fitting a line', [
        line('import numpy as np', ''),
        line('boost = np.array([0.5, 1.0, 1.5, 2.0])', 'Boost in bar.'),
        line('hp = np.array([300, 350, 400, 450])', 'Measured power.'),
        line('X = np.column_stack([boost, np.ones(4)])', 'Inputs plus a column of ones.'),
        line('w, b = np.linalg.lstsq(X, hp, rcond=None)[0]', 'Best-fit slope and intercept.'),
        line('print(round(float(w)), round(float(b)))', '', ('What does this show?', ['`100 250`', '`350 0`'], 0, 'Each bar adds 100 hp from a 250 hp base.')),
    ], output='100 250'),
    teach('Predict and measure error', '''
        Once trained, **predict** new inputs: `w * x + b`.

        Measure quality with **mean absolute error** (MAE): the average distance between predictions and real values. Always measure on data the model **didn't** train on.
    '''),
    read('Prediction and MAE', [
        line('import numpy as np', ''),
        line('w, b = 100.0, 250.0', 'Trained values.'),
        line('test_x = np.array([1.2, 1.8])', 'Unseen inputs.'),
        line('test_y = np.array([372, 428])', 'Their real values.'),
        line('pred = w * test_x + b', ''),
        line('print(float(np.abs(pred - test_y).mean()))', '', ('What does this show?', ['`2.0`', '`0.0`'], 0, 'Off by 2 hp on average.')),
    ], output='2.0'),
    quiz(
        ('What does training a model mean?', ['Writing rules by hand', 'Finding parameters that fit example data'], 1, ''),
        ('Why measure error on unseen data?', ['It is faster', 'To know how well it will do on new inputs'], 1, ''),
    ),
    typealong('Fuel model', '''
        We'll learn fuel use per lap from track-day data, then predict and measure error:

        ```
        w=2.5 b=1.0
        26.0
        0.5
        ```
    ''', ['py.local-model', 'py.numpy', 'py.import', 'py.tuple', 'py.fstring', 'py.print'], [
        bwalk('Import numpy; store `laps = np.array([2, 4, 6, 8])` and `litres = np.array([6.0, 11.0, 16.0, 21.0])`', '', '',
              'import numpy as np\nlaps = np.array([2, 4, 6, 8])\nlitres = np.array([6.0, 11.0, 16.0, 21.0])', '', [probe('data', 'litres.tolist()', '[6.0, 11.0, 16.0, 21.0]', 'Create both arrays.')]),
        bwalk('Fit `w, b` with least squares and show `w=..., b=...` rounded to 1 decimal', '', '',
              'X = np.column_stack([laps, np.ones(len(laps))])\nw, b = np.linalg.lstsq(X, litres, rcond=None)[0]\nprint(f"w={round(float(w), 1)} b={round(float(b), 1)}")', '', [out('fit', 'w=2.5 b=1.0')]),
        bwalk('Predict litres for `10` laps (1 decimal)', '', '', 'print(round(float(w * 10 + b), 1))', '', [out('predict', 'w=2.5 b=1.0\n26.0')]),
        bwalk('MAE on unseen `test_x = np.array([3, 5])`, `test_y = np.array([8.0, 14.0])`, 1 decimal', '', '',
              'test_x = np.array([3, 5])\ntest_y = np.array([8.0, 14.0])\nprint(round(float(np.abs(w * test_x + b - test_y).mean()), 1))', '', [out('mae', 'w=2.5 b=1.0\n26.0\n0.5')]),
    ]),
    assignment('Price model', '''
        Fit `price = w * age + b` with least squares on ages `[1, 2, 3, 4]` and prices `[18000.0, 16000.0, 14000.0, 12000.0]`. Show `w` and `b` rounded to whole numbers (as `w b`), then the predicted price for age `6`, rounded.
    ''', ['Shows `-2000 20000` then `8000`', 'Uses least squares'],
        'import numpy as np\nage = np.array([1, 2, 3, 4])\nprice = np.array([18000.0, 16000.0, 14000.0, 12000.0])\nX = np.column_stack([age, np.ones(len(age))])\nw, b = np.linalg.lstsq(X, price, rcond=None)[0]\nprint(round(float(w)), round(float(b)))\nprint(round(float(w * 6 + b)))',
        ['py.local-model', 'py.numpy', 'py.import', 'py.tuple', 'py.print'],
        [out('Shows `-2000 20000` then `8000`', '-2000 20000\n8000'), pattern('Uses least squares', r'np\.linalg\.lstsq\(', 'Fit with `np.linalg.lstsq`.')],
        ['Same steps as the fuel model.']),
], [('What is MAE?', 'Mean absolute error: the average distance between predictions and real values.')], NP)
