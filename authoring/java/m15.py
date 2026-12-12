# Java Module 15: application security.
MOD[0] = 'java-m15'

CONCEPTS.update({
    'java.passwords': 'password hashing with salts',
    'java.tokens': 'signed tokens with HMAC',
    'java.authz': 'authorisation and input safety',
})

lesson(1, 'Storing passwords', 15, ['java.passwords'], [
    teach('Never store passwords', '''
        Store a **slow, salted hash** instead: PBKDF2, bcrypt or Argon2 (Spring Security's `PasswordEncoder`).

        - **Salt**: random bytes per user, so equal passwords hash differently and precomputed tables fail.
        - **Slow**: many iterations make guessing expensive.
        - Compare with a **constant-time** check (`MessageDigest.isEqual`).

        Plain SHA-256 is too fast for passwords.
    '''),
    jread('PBKDF2', [
        line('byte[] salt = "fixed-demo-salt!".getBytes();', 'Real code: SecureRandom bytes per user.'),
        line('PBEKeySpec spec = new PBEKeySpec("letmein".toCharArray(), salt, 10_000, 256);', '10,000 iterations, 256-bit output.'),
        line('byte[] hash = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256").generateSecret(spec).getEncoded();', ''),
        line('System.out.println(hash.length + " bytes");', '', ('What prints?', ['`32 bytes`', '`256 bytes`'], 0, '256 bits = 32 bytes.')),
    ], output='32 bytes', imports=('javax.crypto.SecretKeyFactory', 'javax.crypto.spec.PBEKeySpec'), throws='Exception'),
    teach('Checked exceptions here', '''
        Crypto APIs throw checked exceptions (`NoSuchAlgorithmException`, `InvalidKeySpecException`), so `main` declares `throws Exception` in these lessons. Real code wraps them once in a helper.
    '''),
    read('Spring Security (reference)', [
        line('PasswordEncoder enc = new BCryptPasswordEncoder();', ''),
        line('String stored = enc.encode(rawPassword);', 'Salt is generated and stored inside the hash string.'),
        line('boolean ok = enc.matches(attempt, stored);', ''),
    ], intro='Read along.'),
    quiz(
        ('Why salt each password?', ['Equal passwords hash differently; precomputed tables fail', 'Speed'], 0, ''),
        ('Why is SHA-256 alone bad for passwords?', ['It is too fast to guess against', 'It is broken'], 0, ''),
    ),
    typealong('Register and log in', '''
        ```
        stored 32-byte hash
        letmein: ok
        password1: rejected
        ```
    ''', ['java.passwords', 'java.exceptions'], [
        walk('Write `static byte[] hash(String password, byte[] salt) throws Exception` with PBKDF2 (10,000 iterations, 256 bits)', '', '',
             M('static byte[] hash(String password, byte[] salt) throws Exception {\n    PBEKeySpec spec = new PBEKeySpec(password.toCharArray(), salt, 10_000, 256);\n    return SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256").generateSecret(spec).getEncoded();\n}'), '',
             [pattern('pbkdf2', r'PBKDF2WithHmacSHA256', 'Use PBKDF2WithHmacSHA256.')]),
        walk('Generate a random salt with `SecureRandom`, store the hash, then verify two attempts with `MessageDigest.isEqual`', '', '',
             '    public static void main(String[] args) throws Exception {\n        byte[] salt = new byte[16];\n        new SecureRandom().nextBytes(salt);\n        byte[] stored = hash("letmein", salt);\n        System.out.println("stored " + stored.length + "-byte hash");\n        for (String attempt : new String[]{"letmein", "password1"}) {\n            boolean ok = MessageDigest.isEqual(stored, hash(attempt, salt));\n            System.out.println(attempt + ": " + (ok ? "ok" : "rejected"));\n        }\n    }\n}', '',
             [out('login', 'stored 32-byte hash\nletmein: ok\npassword1: rejected')]),
    ], start=jstart('java.security.MessageDigest', 'java.security.SecureRandom', 'javax.crypto.SecretKeyFactory', 'javax.crypto.spec.PBEKeySpec')),
    assignment('Different salts', '''
        Hash `"letmein"` twice with PBKDF2 using two different salts (`"salt-one-16bytes".getBytes()` and `"salt-two-16bytes".getBytes()`), and print whether the hashes are equal (`false`).
    ''', ['Prints `false`'],
        jstart('java.security.MessageDigest', 'javax.crypto.SecretKeyFactory', 'javax.crypto.spec.PBEKeySpec') + '\n' + M('static byte[] hash(String password, byte[] salt) throws Exception {\n    PBEKeySpec spec = new PBEKeySpec(password.toCharArray(), salt, 10_000, 256);\n    return SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256").generateSecret(spec).getEncoded();\n}') + '\n\n    public static void main(String[] args) throws Exception {\n        byte[] a = hash("letmein", "salt-one-16bytes".getBytes());\n        byte[] b = hash("letmein", "salt-two-16bytes".getBytes());\n        System.out.println(MessageDigest.isEqual(a, b));\n    }\n}',
        ['java.passwords'], [out('Prints `false`', 'false')], ['Same password, different salt.']),
], [('How should passwords be stored?', 'As slow, salted hashes (PBKDF2, bcrypt, Argon2).')])

lesson(2, 'Signed tokens', 15, ['java.tokens'], [
    teach('Proving a message is genuine', '''
        After login, servers hand out a **token**. To stop users editing it (`role=admin`), the server **signs** it with an **HMAC** using a secret key:

        ```text
        payload = "user=7;role=driver"
        signature = HMAC-SHA256(secret, payload)
        token = payload + "." + base64(signature)
        ```

        Changing the payload breaks the signature. JWTs work this way. The secret lives in config, never in code or git.
    '''),
    jread('HMAC', [
        line('Mac mac = Mac.getInstance("HmacSHA256");', ''),
        line('mac.init(new SecretKeySpec("demo-secret".getBytes(), "HmacSHA256"));', ''),
        line('byte[] sig = mac.doFinal("user=7".getBytes());', ''),
        line('System.out.println(sig.length);', '', ('What prints?', ['`32`', '`7`'], 0, 'SHA-256 gives 32 bytes.')),
    ], output='32', imports=('javax.crypto.Mac', 'javax.crypto.spec.SecretKeySpec'), throws='Exception'),
    teach('Expiry', '''
        Put an expiry time in the payload and reject old tokens. Keep tokens short-lived and send them only over HTTPS.
    '''),
    jread('Base64', [
        line('String b = Base64.getUrlEncoder().withoutPadding().encodeToString("hi!".getBytes());', 'URL-safe text form of bytes.'),
        line('System.out.println(b + " " + new String(Base64.getUrlDecoder().decode(b)));', '', ('What prints?', ['`aGkh hi!`', '`hi! hi!`'], 0, '')),
    ], output='aGkh hi!', imports=('java.util.Base64',)),
    quiz(
        ('What does an HMAC signature prove?', ['The payload was not altered by someone without the key', 'The user\'s password'], 0, ''),
        ('Where does the signing secret live?', ['In configuration/secret storage', 'In the source code'], 0, ''),
    ),
    typealong('Token service', '''
        ```
        valid: user=7;role=driver
        tampered: rejected
        ```
    ''', ['java.tokens', 'java.exceptions'], [
        walk('Write `static String sign(String payload) throws Exception` returning `payload + "." + base64url(hmac)` with a fixed demo secret', '', '',
             M('static final byte[] SECRET = "demo-secret-change-me".getBytes();\n\nstatic String mac(String payload) throws Exception {\n    Mac m = Mac.getInstance("HmacSHA256");\n    m.init(new SecretKeySpec(SECRET, "HmacSHA256"));\n    return Base64.getUrlEncoder().withoutPadding().encodeToString(m.doFinal(payload.getBytes()));\n}\n\nstatic String sign(String payload) throws Exception {\n    return payload + "." + mac(payload);\n}'), '',
             [pattern('hmac', r'HmacSHA256', 'Use HmacSHA256.')]),
        walk('Write `static String verify(String token)` returning the payload or null (constant-time compare); check a real and a tampered token', '', '',
             M('static String verify(String token) throws Exception {\n    int dot = token.lastIndexOf(\'.\');\n    String payload = token.substring(0, dot);\n    boolean ok = MessageDigest.isEqual(mac(payload).getBytes(), token.substring(dot + 1).getBytes());\n    return ok ? payload : null;\n}') + '\n\n    public static void main(String[] args) throws Exception {\n        String t = sign("user=7;role=driver");\n        System.out.println("valid: " + verify(t));\n        String forged = t.replace("role=driver", "role=admin");\n        System.out.println("tampered: " + (verify(forged) == null ? "rejected" : "accepted"));\n    }\n}', '',
             [out('tokens', 'valid: user=7;role=driver\ntampered: rejected')]),
    ], start=jstart('java.security.MessageDigest', 'java.util.Base64', 'javax.crypto.Mac', 'javax.crypto.spec.SecretKeySpec')),
    assignment('Expiry check', '''
        Write `static boolean expired(String payload, long now)` where the payload looks like `user=7;exp=1000`; return true when `now > exp`. Print it for now 900 and 1100.
    ''', ['Prints `false` then `true`'],
        jprog('static boolean expired(String payload, long now) {\n    for (String part : payload.split(";")) {\n        if (part.startsWith("exp=")) return now > Long.parseLong(part.substring(4));\n    }\n    return true;\n}', 'System.out.println(expired("user=7;exp=1000", 900));\nSystem.out.println(expired("user=7;exp=1000", 1100));'),
        ['java.tokens'], [out('Prints `false` then `true`', 'false\ntrue')], ['Missing exp counts as expired.']),
], [('Why sign tokens?', 'So the server can detect any change to their contents.')])

lesson(3, 'Authorisation and input safety', 15, ['java.authz'], [
    teach('Who may do what', '''
        **Authentication**: who are you? **Authorisation**: may you do this? Check permissions on the **server** for every request, not just by hiding buttons:

        ```java
        if (!user.roles().contains(Role.ADMIN)) throw new ForbiddenException();
        ```

        Also check **ownership**: user 7 may read order 7's data, not order 8's (the classic IDOR bug).
    '''),
    jread('Role check', [
        line('Set<String> roles = Set.of("driver");', ''),
        line('System.out.println(allowed(roles, "admin") + " " + allowed(roles, "driver"));', '', ('What prints?', ['`false true`', '`true true`'], 0, '')),
    ], output='false true', imports=('java.util.Set',), pre=[line('static boolean allowed(Set<String> roles, String needed) { return roles.contains(needed); }', '')]),
    teach('Output encoding', '''
        Untrusted text shown in HTML must be **escaped** (`<` → `&lt;`) or it becomes script (XSS). Templating engines (Thymeleaf) escape by default; never build HTML by concatenating user input. SQL: placeholders (Module 10).
    '''),
    jread('Escaping', [
        line('String name = "<script>alert(1)</script>";', ''),
        line('System.out.println(escape(name));', '', ('What prints?', ['`&lt;script&gt;alert(1)&lt;/script&gt;`', 'The script tag'], 0, '')),
    ], output='&lt;script&gt;alert(1)&lt;/script&gt;', pre=[line('static String escape(String s) { return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\\"", "&quot;"); }', 'Escape & first.')]),
    quiz(
        ('Where must permission checks run?', ['On the server for every request', 'Only in the UI'], 0, ''),
        ('What is IDOR?', ['Accessing another user\'s object by changing an id', 'A password attack'], 0, ''),
    ),
    typealong('Order access', '''
        ```
        user 7 -> order 7: allowed
        user 7 -> order 8: forbidden
        admin -> order 8: allowed
        ```
    ''', ['java.authz', 'java.record'], [
        walk('Declare `record User(int id, boolean admin) {}` and `record Order(int id, int ownerId) {}`', '', '', M('record User(int id, boolean admin) {}\n\nrecord Order(int id, int ownerId) {}'), '',
             [pattern('recs', r'record\s+User[\s\S]*record\s+Order', 'Declare both records.')]),
        walk('Write `static boolean canView(User u, Order o)` (admin or owner) and check three requests', '', '',
             M('static boolean canView(User u, Order o) {\n    return u.admin() || o.ownerId() == u.id();\n}') + '\n\n' + JMAIN('User nathan = new User(7, false);\nUser admin = new User(1, true);\nOrder mine = new Order(7, 7);\nOrder other = new Order(8, 8);\nSystem.out.println("user 7 -> order 7: " + (canView(nathan, mine) ? "allowed" : "forbidden"));\nSystem.out.println("user 7 -> order 8: " + (canView(nathan, other) ? "allowed" : "forbidden"));\nSystem.out.println("admin -> order 8: " + (canView(admin, other) ? "allowed" : "forbidden"));'), '',
             [out('authz', 'user 7 -> order 7: allowed\nuser 7 -> order 8: forbidden\nadmin -> order 8: allowed')]),
    ], start=jstart()),
    assignment('Escape a comment', '''
        Write `static String escape(String s)` replacing `&`, `<`, `>` (in that order) and print it for `Tom & Jerry <b>`.
    ''', ['Prints `Tom &amp; Jerry &lt;b&gt;`'],
        jprog('static String escape(String s) {\n    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;");\n}', 'System.out.println(escape("Tom & Jerry <b>"));'),
        ['java.authz'], [out('Prints `Tom &amp; Jerry &lt;b&gt;`', 'Tom &amp; Jerry &lt;b&gt;')], ['Escape & first.']),
], [('Authentication vs authorisation?', 'Authentication: who you are. Authorisation: what you may do.')])
