# Swift Module 12: Apple platform services.
MOD[0] = 'sw-m12'

CONCEPTS.update({
    'sw.notify': 'notifications and NotificationCenter',
    'sw.location': 'location and distance',
    'sw.background': 'background work scheduling',
})

lesson(1, 'Notifications', 15, ['sw.notify'], [
    teach('Two kinds of notification', MAC('''
        **User notifications** (banners) use UserNotifications:

        ```swift
        import UserNotifications

        let center = UNUserNotificationCenter.current()
        try await center.requestAuthorization(options: [.alert, .sound])
        let content = UNMutableNotificationContent()
        content.title = "Oil change due"
        let trigger = UNTimeIntervalNotificationTrigger(timeInterval: 3600, repeats: false)
        try await center.add(UNNotificationRequest(identifier: "oil", content: content, trigger: trigger))
        ```

        Always ask permission first and handle "denied" gracefully.

        **In-app notifications** use Foundation's `NotificationCenter`: one part of the app posts a named event, others observe it. That part runs everywhere.
    ''')),
    sread('NotificationCenter', [
        line('import Foundation', ''),
        line('let lapDone = Notification.Name("lapDone")', ''),
        line('let token = NotificationCenter.default.addObserver(forName: lapDone, object: nil, queue: nil) { note in', '`queue: nil` runs the block right away on the posting thread.'),
        line('    print("lap finished:", note.userInfo?["time"] as? Int ?? 0)', ''),
        line('}', ''),
        line('NotificationCenter.default.post(name: lapDone, object: nil, userInfo: ["time": 58])', ''),
        line('NotificationCenter.default.removeObserver(token)', 'Stop listening.'),
        line('NotificationCenter.default.post(name: lapDone, object: nil, userInfo: ["time": 57])', '', ('Does the second post print?', ['No', 'Yes'], 0, '')),
    ], 'lap finished: 58'),
    teach('Scheduling reminders', '''
        Reminder logic (what to send, when) is plain Swift you can test without a phone.
    '''),
    sread('Service reminders', [
        line('let lastOilChange = 118_000', ''),
        line('let interval = 3_000', ''),
        line('let odometer = 121_600', ''),
        line('let due = lastOilChange + interval', ''),
        line('let message = odometer >= due ? "Oil change overdue by \\(odometer - due) mi" : "Oil OK"', ''),
        line('print(message)', ''),
    ], 'Oil change overdue by 600 mi'),
    quiz(
        ('What must an app do before showing banners?', ['Request authorization', 'Nothing'], 0, ''),
        ('What does NotificationCenter do?', ['Broadcasts named events inside the app', 'Shows banners'], 0, ''),
    ),
    typealong('Event bus', '''
        ```
        dash: lap 58s
        logger: saved lap 58s
        ```
    ''', ['sw.notify', 'sw.closures'], [
        W('A notification name and two observers that record what they received', 'import Foundation\n\nlet lapDone = Notification.Name("lapDone")\nlet center = NotificationCenter.default\nvar received: [String] = []\nlet t1 = center.addObserver(forName: lapDone, object: nil, queue: nil) { note in\n    received.append("dash: lap \\(note.userInfo?["s"] as? Int ?? 0)s")\n}\nlet t2 = center.addObserver(forName: lapDone, object: nil, queue: nil) { note in\n    received.append("logger: saved lap \\(note.userInfo?["s"] as? Int ?? 0)s")\n}',
          [pattern('obs', r'addObserver\s*\(\s*forName', 'Add observers.')]),
        W('Post one event, then print what was received in sorted order', 'center.post(name: lapDone, object: nil, userInfo: ["s": 58])\nfor line in received.sorted() {\n    print(line)\n}',
          [out('post', 'dash: lap 58s\nlogger: saved lap 58s')], 'Every observer runs, but the order is not guaranteed (it differs between macOS and Linux), so never depend on it.'),
    ]),
    assignment('Due soon', '''
        Given `let dueAt = 120_000` and `let odometer = 119_700`, print `due in 300 mi` when within 500 miles, else `OK`.
    ''', ['Prints `due in 300 mi`'],
        'let dueAt = 120_000\nlet odometer = 119_700\nlet left = dueAt - odometer\nprint(left <= 500 ? "due in \\(left) mi" : "OK")', ['sw.notify'],
        [out('Prints `due in 300 mi`', 'due in 300 mi')], ['Subtract, then compare.']),
], [('In-app vs user notifications?', 'NotificationCenter broadcasts events within the app; UNUserNotificationCenter shows system banners.')])

lesson(2, 'Location', 18, ['sw.location'], [
    teach('Core Location', MAC('''
        ```swift
        import CoreLocation

        final class Tracker: NSObject, CLLocationManagerDelegate {
            let manager = CLLocationManager()
            override init() {
                super.init()
                manager.delegate = self
                manager.requestWhenInUseAuthorization()
                manager.startUpdatingLocation()
            }
            func locationManager(_ m: CLLocationManager, didUpdateLocations locs: [CLLocation]) {
                print(locs.last!.coordinate)
            }
        }
        ```

        Add `NSLocationWhenInUseUsageDescription` to Info.plist explaining *why*. Request the least access you need ("when in use" before "always"). `CLLocation.distance(from:)` returns metres.

        The maths behind distance between coordinates is the **haversine formula**, which you can run anywhere.
    ''')),
    sread('Haversine distance', [
        line('import Foundation', 'sin, cos, asin live in Foundation.'),
        line('func distanceKm(_ lat1: Double, _ lon1: Double, _ lat2: Double, _ lon2: Double) -> Double {', ''),
        line('    let r = 6371.0', 'Earth radius in km.'),
        line('    let dLat = (lat2 - lat1) * .pi / 180, dLon = (lon2 - lon1) * .pi / 180', ''),
        line('    let a = sin(dLat / 2) * sin(dLat / 2) + cos(lat1 * .pi / 180) * cos(lat2 * .pi / 180) * sin(dLon / 2) * sin(dLon / 2)', ''),
        line('    return 2 * r * asin(a.squareRoot())', ''),
        line('}', ''),
        line('let houstonToAustin = distanceKm(29.7604, -95.3698, 30.2672, -97.7431)', ''),
        line('print(Int(houstonToAustin.rounded()), "km")', ''),
    ], '235 km'),
    teach('Geofences', '''
        A geofence fires when the user enters or leaves a circle. The check is "distance to centre ≤ radius".
    '''),
    sread('Inside the circle?', [
        line('struct Fence { let name: String; let lat: Double; let lon: Double; let radiusM: Double }', ''),
        line('func inside(_ dLatM: Double, _ dLonM: Double, _ f: Fence) -> Bool {', 'Offsets in metres: fine for small areas.'),
        line('    (dLatM * dLatM + dLonM * dLonM).squareRoot() <= f.radiusM', ''),
        line('}', ''),
        line('let track = Fence(name: "track", lat: 0, lon: 0, radiusM: 500)', ''),
        line('print(inside(300, 300, track), inside(400, 400, track))', '', ('Second result?', ['false', 'true'], 0, '√(400²+400²) ≈ 566 m.')),
    ], 'true false'),
    quiz(
        ('What must Info.plist contain before asking for location?', ['A usage description string', 'Nothing'], 0, ''),
        ('Which permission should you ask for first?', ['When in use', 'Always'], 0, ''),
    ),
    typealong('Lap distance', '''
        ```
        segment 1: 705 m
        ```
    ''', ['sw.location', 'sw.funcs'], [
        W('A haversine function returning metres', 'import Foundation\n\nfunc metres(_ lat1: Double, _ lon1: Double, _ lat2: Double, _ lon2: Double) -> Double {\n    let r = 6_371_000.0\n    let p1 = lat1 * .pi / 180, p2 = lat2 * .pi / 180\n    let dp = (lat2 - lat1) * .pi / 180, dl = (lon2 - lon1) * .pi / 180\n    let a = sin(dp / 2) * sin(dp / 2) + cos(p1) * cos(p2) * sin(dl / 2) * sin(dl / 2)\n    return 2 * r * asin(a.squareRoot())\n}',
          [pattern('hav', r'func\s+metres', 'Write metres().')]),
        W('Measure a downtown segment', 'let d = metres(29.7604, -95.3698, 29.7633, -95.3633)\nprint("segment 1: \\(Int(d.rounded())) m")', [out('seg', 'segment 1: 705 m')]),
    ]),
    assignment('Within range', '''
        Print whether a point 30 m east and 40 m north of a fence centre is inside a 50 m fence (`(30*30 + 40*40).squareRoot() <= 50`).
    ''', ['Prints `true`'],
        'let east = 30.0\nlet north = 40.0\nprint((east * east + north * north).squareRoot() <= 50)', ['sw.location'],
        [out('Prints `true`', 'true')], ['A 3-4-5 triangle: exactly 50.']),
], [('Why ask for "when in use" first?', 'Least privilege: users trust apps that ask only for what they need.')])

lesson(3, 'Background work', 15, ['sw.background'], [
    teach('Running when the app isn\'t open', MAC('''
        iOS suspends apps quickly. To refresh data later, register a **background task**:

        ```swift
        import BackgroundTasks

        BGTaskScheduler.shared.register(forTaskWithIdentifier: "dev.tms.refresh", using: nil) { task in
            refresh(task as! BGAppRefreshTask)
        }
        let req = BGAppRefreshTaskRequest(identifier: "dev.tms.refresh")
        req.earliestBeginDate = Date(timeIntervalSinceNow: 15 * 60)
        try BGTaskScheduler.shared.submit(req)
        ```

        The system decides *when* (battery, network, usage). Your handler must finish quickly and set `task.expirationHandler` to stop cleanly. Treat background time as a bonus, never a guarantee.
    ''')),
    sread('The system picks what runs', [
        line('struct Job { let name: String; let earliest: Int; let needsNetwork: Bool }', '`earliest`: minutes from now.'),
        line('let jobs = [Job(name: "sync laps", earliest: 15, needsNetwork: true),', ''),
        line('            Job(name: "clean cache", earliest: 5, needsNetwork: false),', ''),
        line('            Job(name: "backup", earliest: 60, needsNetwork: true)]', ''),
        line('let now = 30, online = false', 'The scheduler\'s view right now.'),
        line('let runnable = jobs.filter { $0.earliest <= now && (!$0.needsNetwork || online) }', ''),
        line('print(runnable.map { $0.name })', '', ('What can run?', ['`["clean cache"]`', '`["sync laps", "clean cache"]`'], 0, 'Offline, so sync waits.')),
    ], '["clean cache"]'),
    teach('Expiration', '''
        Do work in small chunks and check whether time is up, saving progress so the next run continues.
    '''),
    sread('Chunked work with a budget', [
        line('var pending = Array(1...10)', 'Ten records to upload.'),
        line('var budget = 4', 'The system gives us time for four.'),
        line('while budget > 0, let next = pending.first {', '`while` with conditions, like `if let`.'),
        line('    pending.removeFirst()', ''),
        line('    budget -= 1', ''),
        line('    print("uploaded", next)', ''),
        line('}', ''),
        line('print("left for next time:", pending.count)', ''),
    ], 'uploaded 1\nuploaded 2\nuploaded 3\nuploaded 4\nleft for next time: 6'),
    quiz(
        ('Who decides exactly when a background task runs?', ['The system', 'Your app'], 0, ''),
        ('What should a background handler do when time runs out?', ['Stop cleanly and save progress', 'Keep going'], 0, ''),
    ),
    typealong('Refresh planner', '''
        ```
        run: weather
        run: parts prices
        skip: backup (needs charging)
        ```
    ''', ['sw.background', 'sw.structs', 'sw.loops'], [
        W('A Task model with requirements', 'struct BGJob {\n    let name: String\n    let needsCharging: Bool\n}\n\nlet queue = [BGJob(name: "weather", needsCharging: false), BGJob(name: "parts prices", needsCharging: false), BGJob(name: "backup", needsCharging: true)]',
          [pattern('job', r'struct\s+BGJob', 'Model the job.')]),
        W('Decide what runs while on battery', 'let charging = false\nfor job in queue {\n    if job.needsCharging && !charging {\n        print("skip: \\(job.name) (needs charging)")\n    } else {\n        print("run: \\(job.name)")\n    }\n}',
          [out('plan', 'run: weather\nrun: parts prices\nskip: backup (needs charging)')]),
    ]),
    assignment('Budgeted uploads', '''
        With `var pending = ["a", "b", "c"]` and a budget of 2, remove and count items while budget remains, then print `pending`.
    ''', ['Prints `["c"]`'],
        'var pending = ["a", "b", "c"]\nvar budget = 2\nwhile budget > 0, !pending.isEmpty {\n    pending.removeFirst()\n    budget -= 1\n}\nprint(pending)', ['sw.background'],
        [out('Prints `["c"]`', '["c"]')], ['Stop when the budget hits 0.']),
], [('Can you rely on background tasks running on time?', 'No: the system schedules them; design for delays.')])
