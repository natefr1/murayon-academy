# JavaScript Module 10: Node.js.
MOD[0] = 'js-m10'

CONCEPTS.update({
    'js.fs': 'files with node:fs/promises',
    'js.path': 'paths with node:path',
    'js.process': 'process: argv, env, exit codes',
    'js.node-stream': 'streams and readline',
    'js.http-server': 'HTTP servers with node:http',
})

# ---------------------------------------------------------------- 1
lesson(1, 'Reading and writing files', 15, ['js.fs'], [
    teach('JavaScript outside the browser', '''
        **Node.js** runs JavaScript on your computer or a server, with access to files, the network and processes. Files use `node:fs/promises`:

        ```js
        import { readFile, writeFile } from "node:fs/promises";
        await writeFile("notes.txt", "buy oil\\n");
        const text = await readFile("notes.txt", "utf8");
        ```

        `"utf8"` makes it return text instead of raw bytes.
    '''),
    read('Write, then read', [
        line('import { readFile, writeFile } from "node:fs/promises";', ''),
        line('await writeFile("log.txt", "start\\ndone\\n");', ''),
        line('const text = await readFile("log.txt", "utf8");', ''),
        line('console.log(text.trim().split("\\n").length);', '`trim` drops the final newline; `split` makes lines.', ('What shows?', ['`2`', '`3`'], 0, '')),
    ], output='2'),
    teach('Appending and errors', '''
        `appendFile` adds to the end. Reading a missing file **rejects** with code `ENOENT`:

        ```js
        try {
          await readFile("missing.txt", "utf8");
        } catch (e) {
          console.log(e.code);   // ENOENT
        }
        ```
    '''),
    read('ENOENT', [
        line('import { readFile } from "node:fs/promises";', ''),
        line('try {', ''),
        line('  await readFile("nope.txt", "utf8");', ''),
        line('} catch (e) {', ''),
        line('  console.log(e.code);', ''),
        line('}', '', ('What shows?', ['`ENOENT`', '`404`'], 0, '')),
    ], output='ENOENT'),
    quiz(
        ('What does `"utf8"` do in readFile?', ['Encrypts', 'Returns text instead of bytes'], 1, ''),
        ('Error code for a missing file?', ['`ENOENT`', '`EMISSING`'], 0, ''),
    ),
    typealong('Lap log file', '''
        ```
        3 laps
        best 57
        ```
    ''', ['js.fs', 'js.async-errors', 'js.map-filter', 'js.const', 'js.template', 'js.log'], [
        walk('Import `readFile`, `writeFile`, `appendFile`; write `"58\\n61\\n"` to `laps.txt`; append `"57\\n"`', '', '',
             'import { readFile, writeFile, appendFile } from "node:fs/promises";\nawait writeFile("laps.txt", "58\\n61\\n");\nawait appendFile("laps.txt", "57\\n");', '',
             [pattern('written', r'appendFile\(\s*"laps\.txt"', 'Append the third lap.'), runs()]),
        walk('Read it, turn lines into numbers, log the count and best', '', '',
             'const laps = (await readFile("laps.txt", "utf8")).trim().split("\\n").map(Number);\nconsole.log(`${laps.length} laps`);\nconsole.log(`best ${Math.min(...laps)}`);', '`.map(Number)` converts each line.',
             [out('stats', '3 laps\nbest 57')]),
    ]),
    assignment('Notes file', '''
        Write `"buy oil\\n"` to `notes.txt`, append `"check tires\\n"`, read it back and log the number of lines.
    ''', ['Shows `2`'],
        'import { readFile, writeFile, appendFile } from "node:fs/promises";\nawait writeFile("notes.txt", "buy oil\\n");\nawait appendFile("notes.txt", "check tires\\n");\nconst text = await readFile("notes.txt", "utf8");\nconsole.log(text.trim().split("\\n").length);',
        ['js.fs', 'js.const', 'js.log'], [out('Shows `2`', '2')], ['trim, split, length.']),
], [('Missing file error code?', 'ENOENT.')])

# ---------------------------------------------------------------- 2
lesson(2, 'Paths', 12, ['js.path'], [
    teach('Building file paths safely', '''
        Windows uses `\\` between folders, Linux and macOS use `/`. `node:path` builds paths correctly for the current system:

        ```js
        import path from "node:path";
        path.join("saves", "slot1.json");
        ```

        Never glue paths with `+ "/" +`.
    '''),
    read('join and parts', [
        line('import path from "node:path";', ''),
        line('const p = path.join("data", "2026", "laps.csv");', ''),
        line('console.log(path.basename(p), path.extname(p));', 'File name and extension.', ('What shows?', ['`laps.csv .csv`', '`data .csv`'], 0, '')),
    ], output='laps.csv .csv'),
    teach('Folders', '''
        `mkdir(dir, { recursive: true })` creates folders (and parents), no error if they exist. `readdir(dir)` lists a folder.

        `path.resolve("x")` gives an absolute path from the current folder.
    '''),
    read('mkdir and readdir', [
        line('import { mkdir, writeFile, readdir } from "node:fs/promises";', ''),
        line('import path from "node:path";', ''),
        line('await mkdir(path.join("saves", "slots"), { recursive: true });', ''),
        line('await writeFile(path.join("saves", "slots", "1.json"), "{}");', ''),
        line('console.log(await readdir(path.join("saves", "slots")));', '', ('What shows?', ["`[ '1.json' ]`", '`[]`'], 0, '')),
    ], output="[ '1.json' ]"),
    quiz(
        ('Why use path.join?', ['Speed', 'Correct separators on every OS'], 1, ''),
        ('`path.extname("a.json")`?', ['`json`', '`.json`'], 1, ''),
    ),
    typealong('Save slots', '''
        ```
        [ 'slot1.json', 'slot2.json' ]
        slot2.json
        ```
    ''', ['js.path', 'js.fs', 'js.for', 'js.const', 'js.template', 'js.log'], [
        walk('Import `mkdir`, `writeFile`, `readdir` and `path`; create folder `saves`', '', '',
             'import { mkdir, writeFile, readdir } from "node:fs/promises";\nimport path from "node:path";\nawait mkdir("saves", { recursive: true });', '', [runs(), pattern('mkdir', r'mkdir\(\s*"saves"', 'Create the folder.')]),
        walk('Write `slot1.json` and `slot2.json` inside it (content `"{}"`) using `path.join`', '', '',
             'for (let i = 1; i <= 2; i++) {\n  await writeFile(path.join("saves", `slot${i}.json`), "{}");\n}', '', [runs(), pattern('loop', r'path\.join\(\s*"saves"', 'Join the paths.')]),
        walk('Log the sorted folder listing, then the basename of the last one', '', '',
             'const files = (await readdir("saves")).sort();\nconsole.log(files);\nconsole.log(path.basename(path.join("saves", files.at(-1))));', '',
             [out('listing', "[ 'slot1.json', 'slot2.json' ]\nslot2.json")]),
    ]),
    assignment('Export folder', '''
        Create `exports/2026` (recursive), write `laps.csv` inside it with `"x"`, and log `readdir` of that folder, then the extension of the file.
    ''', ["Shows `[ 'laps.csv' ]` then `.csv`"],
        'import { mkdir, writeFile, readdir } from "node:fs/promises";\nimport path from "node:path";\nconst dir = path.join("exports", "2026");\nawait mkdir(dir, { recursive: true });\nawait writeFile(path.join(dir, "laps.csv"), "x");\nconsole.log(await readdir(dir));\nconsole.log(path.extname("laps.csv"));',
        ['js.path', 'js.fs', 'js.const', 'js.log'], [out("Shows `[ 'laps.csv' ]` then `.csv`", "[ 'laps.csv' ]\n.csv")], ['`{ recursive: true }`']),
], [('How do you build a path?', 'path.join(...).')])

# ---------------------------------------------------------------- 3
lesson(3, 'The process', 12, ['js.process'], [
    teach('Arguments and environment', '''
        - `process.argv`: command-line arguments. `node main.js report Ava` → the extras start at index 2.
        - `process.env.PORT`: environment variables (always strings or undefined).
        - `process.exitCode = 1`: tell the shell the program failed.
    '''),
    read('argv shape', [
        line('const args = ["node", "main.js", "report", "Ava"];', 'What process.argv looks like for `node main.js report Ava`.'),
        line('const [, , command, name] = args;', 'Skip the first two.'),
        line('console.log(command, name);', '', ('What shows?', ['`report Ava`', '`node main.js`'], 0, '')),
    ], output='report Ava'),
    teach('Config from env', '''
        ```js
        const port = Number(process.env.PORT ?? "3000");
        const debug = process.env.DEBUG === "true";
        ```

        Read config once at startup and fail clearly if something required is missing.
    '''),
    read('env with defaults', [
        line('process.env.MODE = "prod";', 'Set here for the demo; normally set by the server.'),
        line('const port = Number(process.env.PORT ?? "3000");', ''),
        line('console.log(process.env.MODE, port);', '', ('What shows?', ['`prod 3000`', '`undefined 3000`'], 0, '')),
    ], output='prod 3000'),
    quiz(
        ('Where do your own arguments start in process.argv?', ['Index 0', 'Index 2'], 1, ''),
        ('What type are env values?', ['Strings (or undefined)', 'Any'], 0, ''),
    ),
    typealong('Config loader', '''
        ```
        port 8080, debug false
        missing API_KEY
        ```
    ''', ['js.process', 'js.function', 'js.if', 'js.async-errors', 'js.const', 'js.template', 'js.log'], [
        walk('Define `loadConfig()`: throw `new Error("missing API_KEY")` if `process.env.API_KEY` is unset; return `{ port: Number(process.env.PORT ?? "3000"), debug: process.env.DEBUG === "true" }`', '', '',
             'function loadConfig() {\n  if (!process.env.API_KEY) {\n    throw new Error("missing API_KEY");\n  }\n  return { port: Number(process.env.PORT ?? "3000"), debug: process.env.DEBUG === "true" };\n}', '',
             [pattern('loadConfig', r'throw\s+new\s+Error\(\s*"missing API_KEY"\s*\)', 'Throw when API_KEY is missing.')]),
        walk('Set `PORT` to `"8080"` and `API_KEY` to `"k"`; log the config', '', '', 'process.env.PORT = "8080";\nprocess.env.API_KEY = "k";\nconst cfg = loadConfig();\nconsole.log(`port ${cfg.port}, debug ${cfg.debug}`);', '',
             [out('config', 'port 8080, debug false')]),
        walk('Delete `API_KEY` and log the error from `loadConfig()`', '', '', 'delete process.env.API_KEY;\ntry {\n  loadConfig();\n} catch (e) {\n  console.log(e.message);\n}', '',
             [out('both', 'port 8080, debug false\nmissing API_KEY')]),
    ]),
    assignment('Database config', '''
        Define `loadDb()` that throws `new Error("missing DB_URL")` if `process.env.DB_URL` is unset, else returns `{ url: process.env.DB_URL, pool: Number(process.env.POOL ?? "5") }`. Set `DB_URL` to `"sqlite:lap.db"` and log `` `${cfg.url} pool ${cfg.pool}` ``; then delete it and log the error message.
    ''', ['Shows `sqlite:lap.db pool 5` then `missing DB_URL`'],
        'function loadDb() {\n  if (!process.env.DB_URL) {\n    throw new Error("missing DB_URL");\n  }\n  return { url: process.env.DB_URL, pool: Number(process.env.POOL ?? "5") };\n}\nprocess.env.DB_URL = "sqlite:lap.db";\nconst cfg = loadDb();\nconsole.log(`${cfg.url} pool ${cfg.pool}`);\ndelete process.env.DB_URL;\ntry {\n  loadDb();\n} catch (e) {\n  console.log(e.message);\n}',
        ['js.process', 'js.function', 'js.if', 'js.async-errors', 'js.const', 'js.template', 'js.log'], [out('Shows `sqlite:lap.db pool 5` then `missing DB_URL`', 'sqlite:lap.db pool 5\nmissing DB_URL')], ['Same shape as loadConfig.']),
], [('How do you read an env var with a default?', '`process.env.X ?? "default"`')])

# ---------------------------------------------------------------- 4
lesson(4, 'Streams', 15, ['js.node-stream'], [
    teach('Huge files, small memory', '''
        `readFile` loads a whole file into memory. For big files, read **line by line** with a stream and `readline`:

        ```js
        import { createReadStream } from "node:fs";
        import readline from "node:readline";
        const rl = readline.createInterface({ input: createReadStream("big.log") });
        for await (const line of rl) { ... }
        ```

        Memory stays flat whether the file is 1 KB or 10 GB.
    '''),
    read('Counting lines', [
        line('import { writeFileSync, createReadStream } from "node:fs";', ''),
        line('import readline from "node:readline";', ''),
        line('writeFileSync("big.log", "ok\\nerror\\nok\\n");', ''),
        line('let errors = 0;', ''),
        line('for await (const line of readline.createInterface({ input: createReadStream("big.log") })) {', ''),
        line('  if (line === "error") errors++;', ''),
        line('}', ''),
        line('console.log(errors);', '', ('What shows?', ['`1`', '`3`'], 0, '')),
    ], output='1'),
    teach('Pipes', '''
        Streams connect: read → transform → write. `pipeline` wires them and handles errors:

        ```js
        await pipeline(createReadStream("in.txt"), createGzip(), createWriteStream("in.txt.gz"));
        ```

        That compresses a file of any size without loading it.
    '''),
    read('Copy with a pipeline', [
        line('import { writeFileSync, readFileSync, createReadStream, createWriteStream } from "node:fs";', ''),
        line('import { pipeline } from "node:stream/promises";', ''),
        line('writeFileSync("a.txt", "RX-7");', ''),
        line('await pipeline(createReadStream("a.txt"), createWriteStream("b.txt"));', ''),
        line('console.log(readFileSync("b.txt", "utf8"));', '', ('What shows?', ['`RX-7`', 'Nothing'], 0, '')),
    ], output='RX-7'),
    quiz(
        ('Why stream a big file?', ['Faster typing', 'Memory stays small'], 1, ''),
        ('What does pipeline do?', ['Connects streams and handles errors', 'Deletes files'], 0, ''),
    ),
    typealong('Log analyser', '''
        ```
        lines 5
        errors 2
        ```
    ''', ['js.node-stream', 'js.fs', 'js.let', 'js.if', 'js.template', 'js.log'], [
        walk('Import `writeFileSync`, `createReadStream`, `readline`; write `server.log` with lines `ok`, `ERROR db`, `ok`, `ERROR disk`, `ok`', '', '',
             'import { writeFileSync, createReadStream } from "node:fs";\nimport readline from "node:readline";\nwriteFileSync("server.log", "ok\\nERROR db\\nok\\nERROR disk\\nok\\n");', '',
             [runs(), pattern('written', r'writeFileSync\(\s*"server\.log"', 'Write the log.')]),
        walk('Stream it line by line counting all lines and lines starting with `ERROR`; log both', '`line.startsWith("ERROR")`', '',
             'let lines = 0;\nlet errors = 0;\nfor await (const line of readline.createInterface({ input: createReadStream("server.log") })) {\n  lines++;\n  if (line.startsWith("ERROR")) errors++;\n}\nconsole.log(`lines ${lines}`);\nconsole.log(`errors ${errors}`);', '',
             [out('counts', 'lines 5\nerrors 2')]),
    ]),
    assignment('Sum a CSV column', '''
        Write `laps.csv` with `"driver,secs\\nAva,58\\nSam,57\\n"`. Stream it with readline, skip the header line, and log the sum of the secs column.
    ''', ['Shows `115`'],
        'import { writeFileSync, createReadStream } from "node:fs";\nimport readline from "node:readline";\nwriteFileSync("laps.csv", "driver,secs\\nAva,58\\nSam,57\\n");\nlet total = 0;\nlet first = true;\nfor await (const line of readline.createInterface({ input: createReadStream("laps.csv") })) {\n  if (first) {\n    first = false;\n    continue;\n  }\n  total += Number(line.split(",")[1]);\n}\nconsole.log(total);',
        ['js.node-stream', 'js.fs', 'js.let', 'js.if', 'js.log'], [out('Shows `115`', '115')], ['`continue` skips to the next line.']),
], [('How do you read a huge file line by line?', 'readline over a read stream with for await.')])

# ---------------------------------------------------------------- 5
lesson(5, 'HTTP servers', 18, ['js.http-server'], [
    teach('Your own server', '''
        `node:http` creates a web server. The callback gets the **request** and a **response** to fill:

        ```js
        import http from "node:http";
        const server = http.createServer((req, res) => {
          res.writeHead(200, { "Content-Type": "text/plain" });
          res.end("hello");
        });
        server.listen(3000);
        ```

        Port `0` lets the OS pick a free port (handy for tests).
    '''),
    read('Serve and call', [
        line('import http from "node:http";', ''),
        line('const server = http.createServer((req, res) => res.end(`you asked for ${req.url}`));', ''),
        line('server.listen(0);', ''),
        line('await new Promise((r) => server.once("listening", r));', 'Wait until it is ready.'),
        line('const res = await fetch(`http://127.0.0.1:${server.address().port}/garage`);', ''),
        line('console.log(await res.text());', ''),
        line('server.close();', '', ('What shows?', ['`you asked for /garage`', '`hello`'], 0, '')),
    ], output='you asked for /garage'),
    teach('Routing and JSON', '''
        Check `req.method` and `req.url` to route:

        ```js
        if (req.method === "GET" && req.url === "/laps") {
          res.writeHead(200, { "Content-Type": "application/json" });
          res.end(JSON.stringify(laps));
        } else {
          res.writeHead(404);
          res.end();
        }
        ```

        Frameworks like Express and Fastify add routing helpers on top of exactly this.
    '''),
    read('A 404', [
        line('import http from "node:http";', ''),
        line('const server = http.createServer((req, res) => { res.writeHead(req.url === "/ok" ? 200 : 404); res.end(); });', ''),
        line('server.listen(0);', ''),
        line('await new Promise((r) => server.once("listening", r));', ''),
        line('const res = await fetch(`http://127.0.0.1:${server.address().port}/nope`);', ''),
        line('console.log(res.status);', ''),
        line('server.close();', '', ('What shows?', ['`404`', '`200`'], 0, '')),
    ], output='404'),
    quiz(
        ('What does `res.end()` do?', ['Closes the server', 'Finishes this response'], 1, ''),
        ('How do you pick a free port in tests?', ['`listen(0)`', '`listen(80)`'], 0, ''),
    ),
    typealong('Laps API', '''
        ```
        200 [58,60]
        404
        ```
    ''', ['js.http-server', 'js.fetch', 'js.json', 'js.if', 'js.else', 'js.async', 'js.const', 'js.log'], [
        walk('Import `http`; create a server: `GET /laps` → 200 JSON `[58, 60]`, else 404; listen on 0 and wait for `listening`', '', '',
             'import http from "node:http";\nconst server = http.createServer((req, res) => {\n  if (req.method === "GET" && req.url === "/laps") {\n    res.writeHead(200, { "Content-Type": "application/json" });\n    res.end(JSON.stringify([58, 60]));\n  } else {\n    res.writeHead(404);\n    res.end();\n  }\n});\nserver.listen(0);\nawait new Promise((r) => server.once("listening", r));', '',
             [pattern('server', r'createServer\([\s\S]*req\.url\s*===\s*"/laps"', 'Route `/laps`.')]),
        walk('Fetch `/laps` (log status and text) and `/x` (log status); close the server', '', '',
             'const base = `http://127.0.0.1:${server.address().port}`;\nconst r1 = await fetch(`${base}/laps`);\nconsole.log(r1.status, await r1.text());\nconst r2 = await fetch(`${base}/x`);\nconsole.log(r2.status);\nserver.close();', '',
             [out('api', '200 [58,60]\n404')]),
    ]),
    assignment('Health endpoint', '''
        Create a server where `GET /health` returns 200 with JSON `{"ok":true}` and anything else 404. Listen on 0, fetch `/health`, log its text, close.
    ''', ['Shows `{"ok":true}`'],
        'import http from "node:http";\nconst server = http.createServer((req, res) => {\n  if (req.method === "GET" && req.url === "/health") {\n    res.writeHead(200, { "Content-Type": "application/json" });\n    res.end(JSON.stringify({ ok: true }));\n  } else {\n    res.writeHead(404);\n    res.end();\n  }\n});\nserver.listen(0);\nawait new Promise((r) => server.once("listening", r));\nconst res = await fetch(`http://127.0.0.1:${server.address().port}/health`);\nconsole.log(await res.text());\nserver.close();',
        ['js.http-server', 'js.fetch', 'js.json', 'js.if', 'js.else', 'js.async', 'js.const', 'js.log'], [out('Shows `{"ok":true}`', '{"ok":true}')], ['Same shape as the laps API.']),
], [('What does an HTTP server callback receive?', 'The request (req) and a response to fill (res).')])
