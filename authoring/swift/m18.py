# Swift Module 18: platform deployment.
MOD[0] = 'sw-m18'

CONCEPTS.update({
    'sw.signing': 'signing, entitlements and Info.plist',
    'sw.versioning': 'versions and build numbers',
    'sw.release': 'TestFlight, CI and release gates',
})

lesson(1, 'Signing and entitlements', 15, ['sw.signing'], [
    teach('Proving who built it', '''
        Every iOS app is **code-signed**: a certificate (your identity, from the Apple Developer Program) plus a **provisioning profile** (which app ID, which devices, which capabilities).

        - **Bundle ID**: `dev.murayon.academy`, unique forever
        - **Entitlements**: capabilities the app may use (push, iCloud, App Groups, Keychain sharing), each enabled for the app ID
        - **Info.plist**: metadata, including the **usage descriptions** iOS shows when asking for camera, location, etc. Missing ones crash the app the moment it asks

        Xcode's "Automatically manage signing" handles most of it. In CI, certificates and profiles are installed from encrypted secrets.
    '''),
    sread('Checking usage descriptions', [
        line('let plist: [String: String] = [', 'A simplified Info.plist.'),
        line('    "CFBundleIdentifier": "dev.murayon.garage",', ''),
        line('    "NSLocationWhenInUseUsageDescription": "Shows your lap on the track map."', ''),
        line(']', ''),
        line('let features = ["location": "NSLocationWhenInUseUsageDescription", "camera": "NSCameraUsageDescription"]', ''),
        line('for feature in features.keys.sorted() {', ''),
        line('    let ok = plist[features[feature]!] != nil', ''),
        line('    print(feature, ok ? "ok" : "MISSING usage description")', ''),
        line('}', '', ('Which one would crash at runtime?', ['camera', 'location'], 0, '')),
    ], 'camera MISSING usage description\nlocation ok'),
    teach('Bundle IDs', '''
        Bundle IDs are reverse-DNS: letters, digits, hyphens and dots, at least two parts.
    '''),
    sread('Validating a bundle ID', [
        line('func validBundleID(_ id: String) -> Bool {', ''),
        line('    let parts = id.split(separator: ".", omittingEmptySubsequences: false)', ''),
        line('    return parts.count >= 2 && parts.allSatisfy { !$0.isEmpty && $0.allSatisfy { $0.isLetter || $0.isNumber || $0 == "-" } }', ''),
        line('}', ''),
        line('print(validBundleID("dev.murayon.academy"), validBundleID("academy"), validBundleID("dev..app"), validBundleID("dev.my app"))', ''),
    ], 'true false false false'),
    quiz(
        ('What happens if an app requests the camera without NSCameraUsageDescription?', ['It crashes', 'It silently fails'], 0, ''),
        ('What does a provisioning profile tie together?', ['App ID, certificate, devices and capabilities', 'Only the icon'], 0, ''),
    ),
    typealong('Entitlement audit', '''
        ```
        push: ok
        icloud: not enabled for app ID
        ```
    ''', ['sw.signing', 'sw.sets', 'sw.loops'], [
        W('What the app uses and what the app ID allows', 'let requested: Set = ["push", "icloud"]\nlet enabledForAppID: Set = ["push", "app-groups"]',
          [pattern('sets', r'let\s+enabledForAppID\s*:\s*Set', 'Declare both sets.')]),
        W('Report each requested entitlement', 'for e in requested.sorted().reversed() {\n    print(enabledForAppID.contains(e) ? "\\(e): ok" : "\\(e): not enabled for app ID")\n}',
          [out('audit', 'push: ok\nicloud: not enabled for app ID')], 'sorted() then reversed() just fixes the print order.'),
    ]),
    assignment('Missing keys', '''
        Print the sorted list of required keys missing from a plist: required `["CFBundleIdentifier", "CFBundleVersion", "NSCameraUsageDescription"]`, present `["CFBundleIdentifier"]`. Use sets.
    ''', ['Prints `["CFBundleVersion", "NSCameraUsageDescription"]`'],
        'let required: Set = ["CFBundleIdentifier", "CFBundleVersion", "NSCameraUsageDescription"]\nlet present: Set = ["CFBundleIdentifier"]\nprint(required.subtracting(present).sorted())', ['sw.signing'],
        [out('Prints `["CFBundleVersion", "NSCameraUsageDescription"]`', '["CFBundleVersion", "NSCameraUsageDescription"]')], ['`subtracting`.']),
], [('What is an entitlement?', 'A capability (push, iCloud, App Groups…) the signed app is allowed to use.')])

lesson(2, 'Versions and builds', 15, ['sw.versioning'], [
    teach('Two numbers', '''
        - **Version** (`CFBundleShortVersionString`): what users see, semantic `MAJOR.MINOR.PATCH` (1.4.2)
        - **Build** (`CFBundleVersion`): must increase for every upload to App Store Connect, even for the same version

        Semantic versioning: bump MAJOR for breaking changes, MINOR for features, PATCH for fixes. Compare versions numerically: `1.10.0` is newer than `1.9.3`, even though it sorts lower as text.
    '''),
    sread('Comparing versions', [
        line('struct Version: Comparable, CustomStringConvertible {', ''),
        line('    let parts: [Int]', ''),
        line('    init(_ s: String) { parts = s.split(separator: ".").map { Int($0) ?? 0 } }', ''),
        line('    static func < (a: Version, b: Version) -> Bool { a.parts.lexicographicallyPrecedes(b.parts) }', 'Compare part by part, as numbers.'),
        line('    var description: String { parts.map(String.init).joined(separator: ".") }', ''),
        line('}', ''),
        line('print("1.10.0" < "1.9.3", Version("1.10.0") > Version("1.9.3"))', 'Text comparison gets it wrong.'),
        line('print(["1.9.3", "1.10.0", "1.2.0"].map(Version.init).max()!)', ''),
    ], 'true true\n1.10.0'),
    teach('Bumping', '''
        A bump resets the lower parts: bumping MINOR on 1.4.2 gives 1.5.0.
    '''),
    sread('bump', [
        line('enum Part { case major, minor, patch }', ''),
        line('func bump(_ v: String, _ p: Part) -> String {', ''),
        line('    var n = v.split(separator: ".").map { Int($0)! }', ''),
        line('    switch p {', ''),
        line('    case .major: n = [n[0] + 1, 0, 0]', ''),
        line('    case .minor: n = [n[0], n[1] + 1, 0]', ''),
        line('    case .patch: n[2] += 1', ''),
        line('    }', ''),
        line('    return n.map(String.init).joined(separator: ".")', ''),
        line('}', ''),
        line('print(bump("1.4.2", .patch), bump("1.4.2", .minor), bump("1.4.2", .major))', ''),
    ], '1.4.3 1.5.0 2.0.0'),
    quiz(
        ('Which number must go up for every App Store Connect upload?', ['The build number', 'The marketing version'], 0, ''),
        ('A new backwards-compatible feature bumps...', ['MINOR', 'MAJOR'], 0, ''),
    ),
    typealong('Release number planner', '''
        ```
        next: 2.0.0 (build 58)
        ```
    ''', ['sw.versioning', 'sw.enums', 'sw.funcs'], [
        W('A Change enum ordered by impact', 'enum Change: Int, Comparable {\n    case fix = 0, feature = 1, breaking = 2\n    static func < (a: Change, b: Change) -> Bool { a.rawValue < b.rawValue }\n}',
          [pattern('change', r'enum\s+Change\s*:\s*Int\s*,\s*Comparable', 'Make Change comparable.')]),
        W('Pick the bump from the biggest change and increment the build', 'let current = [1, 7, 3]\nlet changes: [Change] = [.fix, .breaking, .feature]\nlet build = 57\nlet next: [Int]\nswitch changes.max()! {\ncase .breaking: next = [current[0] + 1, 0, 0]\ncase .feature: next = [current[0], current[1] + 1, 0]\ncase .fix: next = [current[0], current[1], current[2] + 1]\n}\nprint("next: \\(next.map(String.init).joined(separator: ".")) (build \\(build + 1))")',
          [out('next', 'next: 2.0.0 (build 58)')]),
    ]),
    assignment('Newer?', '''
        Write `func isNewer(_ a: String, than b: String) -> Bool` comparing dotted versions numerically with `lexicographicallyPrecedes`. Print `isNewer("2.0.1", than: "2.0.0")` and `isNewer("1.9", than: "1.10")`.
    ''', ['Prints `true false`'],
        'func isNewer(_ a: String, than b: String) -> Bool {\n    let x = a.split(separator: ".").map { Int($0) ?? 0 }\n    let y = b.split(separator: ".").map { Int($0) ?? 0 }\n    return y.lexicographicallyPrecedes(x)\n}\n\nprint(isNewer("2.0.1", than: "2.0.0"), isNewer("1.9", than: "1.10"))', ['sw.versioning'],
        [out('Prints `true false`', 'true false')], ['a is newer if b precedes a.']),
], [('Version vs build number?', 'Version is user-facing semver; build number must increase with every upload.')])

lesson(3, 'Shipping with CI and TestFlight', 18, ['sw.release'], [
    teach('No Mac? Use a cloud Mac', '''
        iOS builds need macOS and Xcode. A **GitHub Actions macOS runner** builds, tests and uploads from any computer:

        ```yaml
        jobs:
          ios:
            runs-on: macos-latest
            steps:
              - uses: actions/checkout@v4
              - run: xcodebuild test -scheme Garage -destination 'platform=iOS Simulator,name=iPhone 16'
              - run: xcodebuild archive -scheme Garage -archivePath build/Garage.xcarchive
              - run: xcodebuild -exportArchive -archivePath build/Garage.xcarchive -exportOptionsPlist ExportOptions.plist -exportPath build
              - run: xcrun altool --upload-app -f build/Garage.ipa --apiKey "$ASC_KEY_ID" --apiIssuer "$ASC_ISSUER"
        ```

        Signing certificates and App Store Connect API keys live in **encrypted secrets**, never in the repo.

        **TestFlight** distributes builds to testers (internal: instant; external: short beta review). Then submit for **App Review** with screenshots, privacy "nutrition labels" and a working demo account if login is required.
    '''),
    sread('A release gate', [
        line('struct Checks { var testsPass: Bool; var buildIncreased: Bool; var privacyLabels: Bool; var screenshots: Int }', ''),
        line('func blockers(_ c: Checks) -> [String] {', ''),
        line('    var out: [String] = []', ''),
        line('    if !c.testsPass { out.append("tests failing") }', ''),
        line('    if !c.buildIncreased { out.append("build number not bumped") }', ''),
        line('    if !c.privacyLabels { out.append("privacy labels missing") }', ''),
        line('    if c.screenshots < 3 { out.append("need 3+ screenshots") }', ''),
        line('    return out', ''),
        line('}', ''),
        line('let b = blockers(Checks(testsPass: true, buildIncreased: false, privacyLabels: true, screenshots: 2))', ''),
        line('print(b.isEmpty ? "ready to submit" : "blocked: " + b.joined(separator: ", "))', ''),
    ], 'blocked: build number not bumped, need 3+ screenshots'),
    teach('Phased rollout', '''
        App Store phased release spreads an update over 7 days (1%, 2%, 5%, 10%, 20%, 50%, 100%) so a bad build reaches few users before you pause it.
    '''),
    sread('Rollout schedule', [
        line('let percents = [1, 2, 5, 10, 20, 50, 100]', ''),
        line('let users = 40_000', ''),
        line('for (day, p) in percents.enumerated() where p <= 10 {', '`where` filters the loop.'),
        line('    print("day \\(day + 1): \\(users * p / 100) users")', ''),
        line('}', ''),
    ], 'day 1: 400 users\nday 2: 800 users\nday 3: 2000 users\nday 4: 4000 users'),
    quiz(
        ('Where do signing certificates live in CI?', ['Encrypted secrets', 'The repository'], 0, ''),
        ('What does a phased release protect against?', ['A bad build reaching everyone at once', 'Slow downloads'], 0, ''),
    ),
    typealong('Pipeline simulator', '''
        ```
        test: ok
        archive: ok
        upload: ok
        TestFlight build 58 ready
        ```
    ''', ['sw.release', 'sw.throws', 'sw.loops'], [
        W('Pipeline steps that can throw', 'enum PipelineError: Error {\n    case failed(String)\n}\n\nfunc run(_ step: String, ok: Bool) throws {\n    guard ok else { throw PipelineError.failed(step) }\n    print("\\(step): ok")\n}',
          [pattern('run', r'func\s+run\s*\(\s*_\s+step', 'Write run(_:ok:).')]),
        W('Run the stages in order, stopping at the first failure', 'let build = 58\ndo {\n    for step in ["test", "archive", "upload"] {\n        try run(step, ok: true)\n    }\n    print("TestFlight build \\(build) ready")\n} catch {\n    print("pipeline stopped: \\(error)")\n}',
          [out('pipe', 'test: ok\narchive: ok\nupload: ok\nTestFlight build 58 ready')]),
    ]),
    assignment('Ready to ship?', '''
        Given `let checks = ["tests": true, "signing": true, "screenshots": false]`, print the sorted names of failing checks, or `ready` if none.
    ''', ['Prints `["screenshots"]`'],
        'let checks = ["tests": true, "signing": true, "screenshots": false]\nlet failing = checks.filter { !$0.value }.map { $0.key }.sorted()\nif failing.isEmpty {\n    print("ready")\n} else {\n    print(failing)\n}', ['sw.release'],
        [out('Prints `["screenshots"]`', '["screenshots"]')], ['Filter the dictionary by value.']),
], [('How do you ship iOS apps without a Mac?', 'A CI macOS runner (e.g. GitHub Actions) builds, signs with secret certificates and uploads to TestFlight.')])
