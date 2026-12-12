# CS Module 19: computer networking.
MOD[0] = 'cs-m19'

CONCEPTS.update({
    'cs.layers': 'network layers, IP and routing',
    'cs.transport': 'TCP vs UDP',
    'cs.web': 'DNS, HTTP and TLS',
})

lesson(1, 'Layers, IP and routing', 15, ['cs.layers'], [
    teach('The stack', '''
        Networking is layered: **link** (Ethernet/Wi-Fi) → **network** (IP: addresses and routing) → **transport** (TCP/UDP: ports, reliability) → **application** (HTTP, DNS).

        An IPv4 address is 32 bits; a **subnet** like `192.168.1.0/24` shares the first 24 bits. **Routers** forward packets hop by hop using the **longest matching prefix** in their routing table.
    '''),
    pread('Subnets with ipaddress', [
        line('import ipaddress', ''),
        line('net = ipaddress.ip_network("192.168.1.0/24")', ''),
        line('print(net.num_addresses, ipaddress.ip_address("192.168.1.42") in net)', '', ('Addresses in a /24?', ['256', '24'], 0, '')),
    ]),
    teach('Longest prefix match', '''
        If several routes match, the most specific (longest prefix) wins.
    '''),
    pread('Routing table', [
        line('import ipaddress', ''),
        line('routes = {"0.0.0.0/0": "ISP", "10.0.0.0/8": "VPN", "10.1.2.0/24": "garage LAN"}', ''),
        line('def route(addr):', ''),
        line('    a = ipaddress.ip_address(addr)', ''),
        line('    best = max((ipaddress.ip_network(n) for n in routes if a in ipaddress.ip_network(n)), key=lambda n: n.prefixlen)', ''),
        line('    return routes[str(best)]', ''),
        line('print(route("10.1.2.7"), route("10.9.9.9"), route("8.8.8.8"))', '', ('Where does 10.9.9.9 go?', ['VPN', 'garage LAN'], 0, '')),
    ]),
    quiz(
        ('Which layer handles addressing and routing?', ['Network (IP)', 'Transport'], 0, ''),
        ('Which route wins when several match?', ['The longest prefix', 'The first listed'], 0, ''),
    ),
    typealong('Subnet planner', '''
        ```
        ```
    ''', ['cs.layers'], pwalks('', [
        ('Split a /24 into four /26 subnets', '', 'import ipaddress\nnet = ipaddress.ip_network("10.0.5.0/24")\nsubs = list(net.subnets(new_prefix=26))\nprint(len(subs), "subnets")', ''),
        ('Print each with its usable host range', '', 'for s in subs:\n    hosts = list(s.hosts())\n    print(s, hosts[0], "-", hosts[-1])', ''),
    ])),
    passign('Same network?', '''
        Print whether `172.16.5.9` and `172.16.200.1` are both in `172.16.0.0/16`.
    ''', 'Prints True', 'import ipaddress\nnet = ipaddress.ip_network("172.16.0.0/16")\nprint(ipaddress.ip_address("172.16.5.9") in net and ipaddress.ip_address("172.16.200.1") in net)', ['cs.layers'], ['Check both addresses.']),
], [('What is longest-prefix matching?', 'Routers pick the most specific route that matches the destination.')])

lesson(2, 'TCP and UDP', 15, ['cs.transport'], [
    teach('Reliable vs fast', '''
        - **TCP**: connection (3-way handshake SYN, SYN-ACK, ACK), ordered, reliable delivery with retransmission, flow and congestion control. HTTP, SSH, databases.
        - **UDP**: no connection, no guarantees, low latency. DNS, games, voice, video, QUIC (HTTP/3) builds its own reliability on UDP.

        **Ports** identify the application on a host: a connection is (src IP, src port, dst IP, dst port, protocol).
    '''),
    pread('A real TCP echo on localhost', [
        line('import socket, threading', ''),
        line('srv = socket.socket(); srv.bind(("127.0.0.1", 0)); srv.listen()', 'Port 0 lets the OS choose a free port.'),
        line('port = srv.getsockname()[1]', ''),
        line('def serve(): c, _ = srv.accept(); c.sendall(c.recv(100).upper()); c.close()', ''),
        line('threading.Thread(target=serve).start()', ''),
        line('cli = socket.create_connection(("127.0.0.1", port)); cli.sendall(b"rpm 7200")', ''),
        line('print(cli.recv(100).decode()); cli.close(); srv.close()', '', ('What comes back?', ['RPM 7200', 'rpm 7200'], 0, '')),
    ]),
    teach('UDP datagrams', '''
        UDP sends self-contained datagrams; each `sendto` is one message.
    '''),
    pread('UDP on localhost', [
        line('import socket', ''),
        line('rx = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); rx.bind(("127.0.0.1", 0))', ''),
        line('tx = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)', ''),
        line('tx.sendto(b"lap 3: 61.4", rx.getsockname())', ''),
        line('data, _ = rx.recvfrom(100); print(data.decode()); rx.close(); tx.close()', '', ('Was a connection set up?', ['No', 'Yes'], 0, '')),
    ]),
    quiz(
        ('Which protocol guarantees ordered delivery?', ['TCP', 'UDP'], 0, ''),
        ('Why do games often use UDP?', ['Low latency; old data is useless anyway', 'It is encrypted'], 0, ''),
    ),
    typealong('Packet loss simulation', '''
        ```
        ```
    ''', ['cs.transport'], pwalks('', [
        ('Simulate a lossy link deterministically', '', 'packets = list(range(1, 11))\nlost = {3, 7}\nreceived = [p for p in packets if p not in lost]\nprint("UDP received:", received)', ''),
        ('TCP-style retransmission until all arrive', '', 'retries = 0\nmissing = [p for p in packets if p not in received]\nfor p in missing:\n    retries += 1\n    received.append(p)\nprint("TCP delivered:", sorted(received) == packets, "retransmissions:", retries)', ''),
    ])),
    passign('Handshake', '''
        Print the three TCP handshake messages in order joined by ` -> `.
    ''', 'Prints SYN -> SYN-ACK -> ACK', 'print(" -> ".join(["SYN", "SYN-ACK", "ACK"]))', ['cs.transport'], ['Three steps.']),
], [('TCP vs UDP?', 'TCP: reliable, ordered, connection-based. UDP: connectionless, fast, no guarantees.')])

lesson(3, 'DNS, HTTP and TLS', 15, ['cs.web'], [
    teach('Loading a web page', '''
        1. **DNS** resolves `tms.dev` to an IP (cached at many levels; records A, AAAA, CNAME, MX)
        2. **TCP** connection (or QUIC for HTTP/3)
        3. **TLS** handshake: certificate check, key exchange, then everything is encrypted
        4. **HTTP** request: method, path, headers; response: status, headers, body

        Status classes: 2xx ok, 3xx redirect, 4xx client error, 5xx server error.
    '''),
    pread('Parsing an HTTP request', [
        line('raw = "GET /parts?make=mazda HTTP/1.1\\r\\nHost: tms.dev\\r\\nAccept: text/html\\r\\n\\r\\n"', ''),
        line('head = raw.split("\\r\\n\\r\\n")[0].split("\\r\\n")', ''),
        line('method, target, version = head[0].split()', ''),
        line('headers = dict(h.split(": ", 1) for h in head[1:])', ''),
        line('print(method, target, headers["Host"])', ''),
    ]),
    teach('URLs', '''
        `urllib.parse` splits URLs into scheme, host, path and query.
    '''),
    pread('URL parts', [
        line('from urllib.parse import urlparse, parse_qs', ''),
        line('u = urlparse("https://tms.dev:8443/parts?make=mazda&sort=price")', ''),
        line('print(u.scheme, u.hostname, u.port, u.path, parse_qs(u.query)["sort"])', ''),
    ]),
    quiz(
        ('What does DNS do?', ['Turns names into IP addresses', 'Encrypts traffic'], 0, ''),
        ('A 404 is which class?', ['4xx client error', '5xx server error'], 0, ''),
    ),
    typealong('Mini HTTP server', '''
        ```
        ```
    ''', ['cs.web', 'cs.transport'], pwalks('', [
        ('A handler that builds a response for a path', '', 'def handle(request_line):\n    method, path, _ = request_line.split()\n    if path == "/health":\n        return "HTTP/1.1 200 OK\\r\\nContent-Length: 2\\r\\n\\r\\nok"\n    return "HTTP/1.1 404 Not Found\\r\\nContent-Length: 9\\r\\n\\r\\nnot found"\n\nprint(handle("GET /health HTTP/1.1").split("\\r\\n")[0])', ''),
        ('Status of an unknown path', '', 'print(handle("GET /nope HTTP/1.1").split("\\r\\n")[0])', ''),
    ])),
    passign('Query string', '''
        Print the value of `lap` in `https://murayon.dev/timer?driver=ava&lap=12` using urlparse and parse_qs.
    ''', 'Prints 12', 'from urllib.parse import urlparse, parse_qs\nprint(parse_qs(urlparse("https://murayon.dev/timer?driver=ava&lap=12").query)["lap"][0])', ['cs.web'], ['parse_qs returns lists.']),
], [('Steps to load an HTTPS page?', 'DNS lookup, TCP (or QUIC) connection, TLS handshake, HTTP request and response.')])
