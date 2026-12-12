# Bash Module 8: networking.
MOD[0] = 'sh-m08'

CONCEPTS.update({
    'sh.param-exp': 'parameter expansion: trimming and replacing',
    'sh.http': 'curl and HTTP responses',
    'sh.netparse': 'hosts, ports and connection checks',
})

lesson(1, 'Parameter expansion', 15, ['sh.param-exp'], [
    teach('String surgery without tools', '''
        | syntax | result for `u=https://api.murayon.dev/v1/users` |
        |---|---|
        | `${u#*://}` | strip shortest prefix up to `://` → `api.murayon.dev/v1/users` |
        | `${u%%/*}` | strip longest suffix from `/` |
        | `${u##*/}` | last path part → `users` |
        | `${u/v1/v2}` | replace first match |
        | `${#u}` | length |

        `#` trims the front, `%` the back; doubled means greedy.
    '''),
    sread('Splitting a URL', [
        line('u="https://api.murayon.dev/v1/users"', ''),
        line('rest=${u#*://}', 'Drop the scheme.'),
        line('host=${rest%%/*}', 'Keep everything before the first slash.'),
        line('echo "$host ${u##*/}"', '', ('What prints?', ['`api.murayon.dev users`', '`https users`'], 0, '')),
    ], output='api.murayon.dev users'),
    teach('Replace and default', '''
        `${v//a/b}` replaces **all** matches. Combined with `${v:-default}` from Module 2, most string work needs no external program.
    '''),
    sread('Replace all', [
        line('path="a/b/c"', ''),
        line('echo "${path//\\//.} has ${#path} chars"', '`\\/` is an escaped slash in the pattern.', ('What prints?', ['`a.b.c has 5 chars`', '`a/b/c has 3 chars`'], 0, '')),
    ], output='a.b.c has 5 chars'),
    quiz(
        ('`${f%.txt}` for `notes.txt`?', ['`notes`', '`txt`'], 0, ''),
        ('`${f##*/}` gives?', ['The part after the last slash', 'The directory'], 0, ''),
    ),
    typealong('Endpoint parser', '''
        ```
        scheme: https
        host: telemetry.tms.dev
        port: 8443
        ```
    ''', ['sh.param-exp', 'sh.vars'], [
        walk('Store the URL and print the scheme', '', '', 'u="https://telemetry.tms.dev:8443/ingest"\necho "scheme: ${u%%://*}"', '', [out('scheme', 'scheme: https')]),
        walk('Extract host and port', '', '', 'hp=${u#*://}\nhp=${hp%%/*}\necho "host: ${hp%%:*}"\necho "port: ${hp##*:}"', '', [out('hostport', 'scheme: https\nhost: telemetry.tms.dev\nport: 8443')]),
    ]),
    assignment('File extension', '''
        For `f="report.final.pdf"`, print the extension and the name without it: `pdf report.final`.
    ''', ['Prints `pdf report.final`'],
        'f="report.final.pdf"\necho "${f##*.} ${f%.*}"', ['sh.param-exp'],
        [out('Prints `pdf report.final`', 'pdf report.final')], ['## greedy from front, % shortest from back.']),
], [('Which expansion strips from the front?', '# (shortest) and ## (longest).')])

lesson(2, 'HTTP with curl', 15, ['sh.http'], [
    teach('curl', '''
        `curl` talks HTTP:

        ```bash
        curl -s https://api.example.com/health          # body only
        curl -s -o /dev/null -w '%{http_code}' URL      # just the status
        curl -sf URL || echo "down"                    # -f fails on 4xx/5xx
        curl -s -X POST -H 'Content-Type: application/json' -d '{"a":1}' URL
        ```

        Lessons run offline, so we practise on saved responses.
    '''),
    sread('Reading a saved response', [
        line("cat > resp.txt <<'EOF'\nHTTP/1.1 503 Service Unavailable\nContent-Type: text/plain\n\ndown for maintenance\nEOF", 'A raw response: status line, headers, blank line, body.'),
        line("code=$(head -n 1 resp.txt | awk '{ print $2 }')", ''),
        line('echo "status $code"', '', ('What prints?', ['`status 503`', '`status HTTP/1.1`'], 0, '')),
    ], output='status 503'),
    teach('Status classes', '''
        2xx success, 3xx redirect, 4xx client error (bad request, 404), 5xx server error. Monitoring scripts usually alert on anything not 2xx.
    '''),
    sread('Body after the blank line', [
        line("printf 'HTTP/1.1 200 OK\\nX-Id: 7\\n\\n{\"ok\":true}\\n' > r.txt", ''),
        line("sed '1,/^$/d' r.txt", 'Delete from line 1 through the first empty line.', ('What prints?', ['`{"ok":true}`', 'The headers'], 0, '')),
    ], output='{"ok":true}'),
    quiz(
        ('What does `curl -f` do?', ['Fails on HTTP errors', 'Follows redirects'], 0, ''),
        ('A 404 is which class?', ['Client error', 'Server error'], 0, ''),
    ),
    typealong('Status classifier', '''
        ```
        200 ok
        301 redirect
        404 client error
        502 server error
        ```
    ''', ['sh.http', 'sh.functions'], [
        walk('Write `classify()` using case on the first digit', '', '', 'classify() {\n  case "$1" in\n    2??) echo "$1 ok" ;;\n    3??) echo "$1 redirect" ;;\n    4??) echo "$1 client error" ;;\n    *) echo "$1 server error" ;;\n  esac\n}', '`?` matches one character in case patterns.', [pattern('classify', r'classify\s*\(\)', 'Define classify().')]),
        walk('Classify four codes', '', '', 'for c in 200 301 404 502; do classify "$c"; done', '', [out('classes', '200 ok\n301 redirect\n404 client error\n502 server error')]),
    ]),
    assignment('Header value', '''
        From a saved response containing the header `Content-Length: 512`, print `512` using `grep` and `cut -d' ' -f2`.
    ''', ['Prints `512`'],
        "printf 'HTTP/1.1 200 OK\\nContent-Length: 512\\n\\nbody\\n' > r.txt\ngrep '^Content-Length:' r.txt | cut -d' ' -f2", ['sh.http'],
        [out('Prints `512`', '512')], ['grep the header line, cut field 2.']),
], [('How do you get only the status code with curl?', "curl -s -o /dev/null -w '%{http_code}' URL")])

lesson(3, 'Hosts and ports', 15, ['sh.netparse'], [
    teach('Name resolution and ports', '''
        `/etc/hosts` maps names to IPs before DNS. A service listens on a **port**: 22 SSH, 80 HTTP, 443 HTTPS, 5432 Postgres.

        Tools: `ping host`, `nslookup host`, `ss -tlnp` (listening ports, Linux), `nc -z host port` (is it open?). Bash itself can test a port: `(echo > /dev/tcp/host/22) 2>/dev/null && echo open`.
    '''),
    sread('Parsing a hosts file', [
        line("cat > hosts <<'EOF'\n127.0.0.1 localhost\n10.0.0.5 db.internal\n# 10.0.0.9 old.internal\n10.0.0.7 web.internal\nEOF", ''),
        line("grep -v '^#' hosts | awk '$2 ~ /internal/ { print $2 \" -> \" $1 }'", '', ('How many lines print?', ['2', '3'], 0, 'The commented line is skipped.')),
    ], output='db.internal -> 10.0.0.5\nweb.internal -> 10.0.0.7'),
    teach('Well-known ports', '''
        Firewall rules and config checks often need the port for a service name. A small `case` lookup keeps scripts readable.
    '''),
    sread('Service ports', [
        line('port_of() { case "$1" in ssh) echo 22 ;; http) echo 80 ;; https) echo 443 ;; postgres) echo 5432 ;; *) echo "?" ;; esac; }', ''),
        line('echo "$(port_of ssh) $(port_of postgres)"', '', ('What prints?', ['`22 5432`', '`80 443`'], 0, '')),
    ], output='22 5432'),
    quiz(
        ('Default HTTPS port?', ['443', '80'], 0, ''),
        ('What is checked before DNS?', ['/etc/hosts', 'The router'], 0, ''),
    ),
    typealong('Firewall audit', '''
        ```
        22/tcp open (ssh)
        5432/tcp open (postgres) WARNING: database exposed
        ```
    ''', ['sh.netparse', 'sh.loops'], [
        walk('Save a list of open ports', '', '', "printf '22\\n5432\\n' > open_ports.txt", '', [pattern('ports', r'open_ports\.txt', 'Write the list.')]),
        walk('Report each, warning about the database port', '', '', 'while IFS= read -r p; do\n  case "$p" in\n    22) echo "$p/tcp open (ssh)" ;;\n    5432) echo "$p/tcp open (postgres) WARNING: database exposed" ;;\n  esac\ndone < open_ports.txt', '', [out('audit', '22/tcp open (ssh)\n5432/tcp open (postgres) WARNING: database exposed')]),
    ]),
    assignment('Lookup a host', '''
        Write a hosts file with `10.0.0.5 db.internal` and `10.0.0.7 web.internal`, then print the IP for `web.internal` with awk.
    ''', ['Prints `10.0.0.7`'],
        "printf '10.0.0.5 db.internal\\n10.0.0.7 web.internal\\n' > hosts\nawk '$2 == \"web.internal\" { print $1 }' hosts", ['sh.netparse'],
        [out('Prints `10.0.0.7`', '10.0.0.7')], ['Match field 2, print field 1.']),
], [('How can pure Bash test a TCP port?', 'Redirect to /dev/tcp/host/port and check success.')])
