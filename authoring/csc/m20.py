# CS Module 20: programming language theory.
MOD[0] = 'cs-m20'

CONCEPTS.update({
    'cs.lexing': 'lexing: text to tokens',
    'cs.parsing': 'parsing: tokens to ASTs',
    'cs.interp': 'interpreters, compilers and type systems',
})

lesson(1, 'Lexing', 15, ['cs.lexing'], [
    teach('From characters to tokens', '''
        A language implementation is a pipeline: **lexer** (characters → tokens) → **parser** (tokens → abstract syntax tree) → **checker** (types, names) → **interpreter** or **compiler** (to bytecode or machine code).

        A lexer groups characters into **tokens**: numbers, identifiers, operators, skipping whitespace. Regular expressions describe token shapes.
    '''),
    pread('A regex lexer', [
        line('import re', ''),
        line('TOKEN = re.compile(r"\\s*(?:(\\d+\\.?\\d*)|([A-Za-z_]\\w*)|(.))")', 'Number, identifier, or single-character symbol.'),
        line('def lex(src):', ''),
        line('    out = []', ''),
        line('    for num, name, sym in TOKEN.findall(src):', ''),
        line('        out.append(("NUM", num) if num else ("ID", name) if name else ("SYM", sym))', ''),
        line('    return out', ''),
        line('print(lex("hp = 255 * 1.2"))', ''),
    ]),
    teach('Python\'s own lexer', '''
        The `tokenize` module shows how Python itself sees your code.
    '''),
    pread('tokenize', [
        line('import io, tokenize', ''),
        line('toks = tokenize.generate_tokens(io.StringIO("rpm = 7200 + 300\\n").readline)', ''),
        line('print([t.string for t in toks if t.string.strip()])', ''),
    ]),
    quiz(
        ('What does a lexer produce?', ['Tokens', 'An AST'], 0, ''),
        ('First stage of a compiler?', ['Lexing', 'Code generation'], 0, ''),
    ),
    typealong('Lexer with keywords', '''
        ```
        ```
    ''', ['cs.lexing'], pwalks('', [
        ('Token patterns including keywords', '', 'import re\nKEYWORDS = {"let", "print"}\nPAT = re.compile(r"\\s*(?:(\\d+)|([a-z_]\\w*)|(\\S))")\n\ndef lex(src):\n    toks = []\n    for num, word, sym in PAT.findall(src):\n        if num:\n            toks.append(("NUM", int(num)))\n        elif word:\n            toks.append(("KW" if word in KEYWORDS else "ID", word))\n        elif sym:\n            toks.append(("SYM", sym))\n    return toks\n\nprint(lex("let boost = 14"))', ''),
        ('Lex a print statement', '', 'print(lex("print boost + 2"))', ''),
    ])),
    passign('Count tokens', '''
        Lex `"x1 = y + 42"` with `re.findall(r"\\d+|[A-Za-z_]\\w*|\\S", src)` and print the number of tokens.
    ''', 'Prints 5', 'import re\nprint(len(re.findall(r"\\d+|[A-Za-z_]\\w*|\\S", "x1 = y + 42")))', ['cs.lexing'], ['x1, =, y, +, 42.']),
], [('What is a token?', 'A meaningful unit of source text: number, name, operator, keyword.')])

lesson(2, 'Parsing', 15, ['cs.parsing'], [
    teach('Grammar and trees', '''
        A **grammar** defines valid programs:

        ```
        expr   := term (("+" | "-") term)*
        term   := factor (("*" | "/") factor)*
        factor := NUMBER | "(" expr ")"
        ```

        A **recursive descent** parser has one function per rule. Precedence falls out of the structure: `*` binds tighter because `term` sits below `expr`. The result is an **abstract syntax tree (AST)**.
    '''),
    pread('Python\'s AST', [
        line('import ast', ''),
        line('tree = ast.parse("2 + 3 * 4", mode="eval")', ''),
        line('print(ast.dump(tree.body))', 'Multiplication is nested deeper: it happens first.'),
    ]),
    teach('Evaluating a tree', '''
        Walking the AST bottom-up evaluates the expression.
    '''),
    pread('Walking the AST', [
        line('import ast, operator', ''),
        line('OPS = {ast.Add: operator.add, ast.Mult: operator.mul, ast.Sub: operator.sub}', ''),
        line('def ev(n): return n.value if isinstance(n, ast.Constant) else OPS[type(n.op)](ev(n.left), ev(n.right))', ''),
        line('print(ev(ast.parse("(2 + 3) * 4 - 1", mode="eval").body))', ''),
    ]),
    quiz(
        ('What does a parser produce?', ['An abstract syntax tree', 'Machine code'], 0, ''),
        ('How does recursive descent get precedence?', ['Lower-precedence rules call higher ones', 'By sorting tokens'], 0, ''),
    ),
    typealong('Recursive descent calculator', '''
        ```
        ```
    ''', ['cs.parsing', 'cs.lexing'], pwalks('', [
        ('Tokens and a cursor', '', 'import re\n\nclass Parser:\n    def __init__(self, src):\n        self.toks = re.findall(r"\\d+|[-+*/()]", src)\n        self.i = 0\n\n    def peek(self):\n        return self.toks[self.i] if self.i < len(self.toks) else None\n\n    def take(self):\n        self.i += 1\n        return self.toks[self.i - 1]\n\nprint(Parser("2 + 3 * 4").toks)', ''),
        ('expr / term / factor', '', 'def expr(self):\n    v = self.term()\n    while self.peek() in ("+", "-"):\n        v = v + self.term() if self.take() == "+" else v - self.term()\n    return v\n\ndef term(self):\n    v = self.factor()\n    while self.peek() in ("*", "/"):\n        v = v * self.factor() if self.take() == "*" else v / self.factor()\n    return v\n\ndef factor(self):\n    t = self.take()\n    if t == "(":\n        v = self.expr()\n        self.take()\n        return v\n    return int(t)\n\nParser.expr, Parser.term, Parser.factor = expr, term, factor\nprint(Parser("2 + 3 * 4").expr(), Parser("(2 + 3) * 4").expr())', ''),
    ])),
    passign('Node count', '''
        Parse `"a * (b + c) - d"` with `ast.parse(..., mode="eval")` and print the number of `ast.BinOp` nodes using `ast.walk`.
    ''', 'Prints 3', 'import ast\ntree = ast.parse("a * (b + c) - d", mode="eval")\nprint(sum(isinstance(n, ast.BinOp) for n in ast.walk(tree)))', ['cs.parsing'], ['ast.walk visits every node.']),
], [('What is an AST?', 'A tree representing the structure of a program, without punctuation details.')])

lesson(3, 'Interpreters, compilers and types', 15, ['cs.interp'], [
    teach('Running the tree', '''
        - An **interpreter** walks the AST (or bytecode) and executes it directly.
        - A **compiler** translates it to another language, often machine code, ahead of time. **JIT** compilers do it at runtime for hot code.
        - Python compiles to **bytecode** for its virtual machine (`dis` shows it).

        **Type systems** catch errors before running: **static** (C, Rust, TypeScript) vs **dynamic** (Python, Lua); **strong** vs **weak** conversions; **inference** fills in types for you.
    '''),
    pread('Python bytecode', [
        line('import dis', ''),
        line('def power(hp, boost): return hp * (1 + boost / 14.7)', ''),
        line('ops = [i.opname for i in dis.get_instructions(power)]', ''),
        line('print("RETURN_VALUE" in ops, any(o.startswith("BINARY") for o in ops))', 'Exact names vary by Python version.', ('Does Python compile to bytecode?', ['Yes', 'No'], 0, '')),
    ]),
    teach('A type checker', '''
        A checker walks the AST computing a type for each node and reports mismatches before execution.
    '''),
    pread('Tiny type check', [
        line('def typeof(node):', ''),
        line('    if isinstance(node, int): return "int"', ''),
        line('    if isinstance(node, str): return "str"', ''),
        line('    op, l, r = node', ''),
        line('    lt, rt = typeof(l), typeof(r)', ''),
        line('    if lt != rt: raise TypeError(f"cannot {op} {lt} and {rt}")', ''),
        line('    return lt', ''),
        line('print(typeof(("+", 1, ("*", 2, 3))))', ''),
        line('try: typeof(("+", 1, "rx"))', ''),
        line('except TypeError as e: print("type error:", e)', '', ('Caught before running?', ['Yes', 'No'], 0, '')),
    ]),
    quiz(
        ('Interpreter vs compiler?', ['Executes directly vs translates ahead of time', 'Same thing'], 0, ''),
        ('Static typing checks types when?', ['Before the program runs', 'Only at runtime'], 0, ''),
    ),
    typealong('A tiny language', '''
        ```
        ```
    ''', ['cs.interp', 'cs.parsing', 'cs.lexing'], pwalks('', [
        ('An evaluator for let/print statements', '', 'import re\n\ndef run(program):\n    env = {}\n    for line in program.strip().splitlines():\n        toks = re.findall(r"\\d+|[a-z_]\\w*|[-+*/=]", line)\n        if toks[0] == "let":\n            env[toks[1]] = evaluate(toks[3:], env)\n        elif toks[0] == "print":\n            print(evaluate(toks[1:], env))\n\ndef evaluate(toks, env):\n    value = lambda t: int(t) if t.isdigit() else env[t]\n    total = value(toks[0])\n    for op, t in zip(toks[1::2], toks[2::2]):\n        total = {"+": total + value(t), "-": total - value(t), "*": total * value(t)}[op]\n    return total\n\nprint("interpreter ready")', 'Left-to-right evaluation keeps it short (no precedence).'),
        ('Run a program', '', 'run("""\nlet hp = 200\nlet gain = 55\nprint hp + gain\nprint hp * 2\n""")', ''),
    ])),
    passign('Constant folding', '''
        A compiler optimisation: replace `("+", 2, 3)` with `5`. Write `fold(node)` that recursively folds tuples of `("+"|"*", a, b)` when both sides become ints, and print `fold(("*", ("+", 2, 3), 4))`.
    ''', 'Prints 20', 'def fold(n):\n    if not isinstance(n, tuple):\n        return n\n    op, a, b = n[0], fold(n[1]), fold(n[2])\n    if isinstance(a, int) and isinstance(b, int):\n        return a + b if op == "+" else a * b\n    return (op, a, b)\n\nprint(fold(("*", ("+", 2, 3), 4)))', ['cs.interp'], ['Fold children first.']),
], [('Stages of a language implementation?', 'Lexer, parser, checker, then interpreter or compiler.')])
