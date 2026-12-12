# C Module 6: data modelling.
MOD[0] = 'c-m06'

CONCEPTS.update({
    'c.structs': 'structs, typedef and ->',
    'c.enums': 'enums and switch',
    'c.unions': 'unions and tagged unions',
})

lesson(1, 'Structs', 15, ['c.structs'], [
    teach('Grouping fields', '''
        ```c
        typedef struct {
            char driver[16];
            int secs;
        } Lap;

        Lap l = {"Ava", 58};          // or designated: {.driver = "Ava", .secs = 58}
        Lap *p = &l;
        p->secs += 1;                 // -> = (*p).secs
        ```

        Pass big structs by pointer (`const Lap *`) to avoid copying. Arrays of structs are C's tables.
    '''),
    cread('Designated initialisers', [
        line('Lap l = {.driver = "Sam", .secs = 57};', ''),
        line('Lap *p = &l;', ''),
        line('p->secs -= 1;', ''),
        line('printf("%s %d\\n", l.driver, l.secs);', '', ('What prints?', ['`Sam 56`', '`Sam 57`'], 0, '')),
    ], output='Sam 56', pre=[line('typedef struct { char driver[16]; int secs; } Lap;', '')]),
    teach('Functions on structs', '''
        C "methods" are functions taking a pointer first: `void lap_print(const Lap *l)`, `void tank_fill(Tank *t, double l)`. Naming them `type_action` keeps code organised.
    '''),
    cread('Array of structs', [
        line('Lap laps[] = {{"Ava", 58}, {"Sam", 57}};', ''),
        line('for (size_t i = 0; i < 2; i++) lap_print(&laps[i]);', ''),
    ], output='Ava: 58s\nSam: 57s', pre=[line('typedef struct { char driver[16]; int secs; } Lap;', ''), line('void lap_print(const Lap *l) { printf("%s: %ds\\n", l->driver, l->secs); }', '')]),
    quiz(
        ('`p->secs` means...', ['`(*p).secs`', '`p.secs`'], 0, ''),
        ('Why pass `const Lap *` instead of `Lap`?', ['Avoids copying and promises no change', 'Required by C'], 0, ''),
    ),
    typealong('Fuel tank', '''
        ```
        level 45.0 / 60.0
        level 60.0 / 60.0
        level 52.0 / 60.0
        ```
    ''', ['c.structs', 'c.functions'], [
        walk('Declare `typedef struct { double capacity, level; } Tank;` and functions `tank_fill`, `tank_burn` (clamped) and `tank_show`', '', '',
             'typedef struct {\n    double capacity, level;\n} Tank;\n\nvoid tank_fill(Tank *t, double l) {\n    t->level += l;\n    if (t->level > t->capacity) t->level = t->capacity;\n}\n\nvoid tank_burn(Tank *t, double l) {\n    t->level -= l;\n    if (t->level < 0) t->level = 0;\n}\n\nvoid tank_show(const Tank *t) {\n    printf("level %.1f / %.1f\\n", t->level, t->capacity);\n}', '',
             [pattern('tank', r'void\s+tank_fill\s*\(\s*Tank\s*\*\s*t', 'Take Tank *.')]),
        walk('Fill 45, show; fill 30, show; burn 8, show', '', '', MAIN('Tank t = {.capacity = 60};\ntank_fill(&t, 45);\ntank_show(&t);\ntank_fill(&t, 30);\ntank_show(&t);\ntank_burn(&t, 8);\ntank_show(&t);'), '',
             [out('tank', 'level 45.0 / 60.0\nlevel 60.0 / 60.0\nlevel 52.0 / 60.0')]),
    ], start=head('stdio.h')),
    assignment('Parts table', '''
        Declare `typedef struct { const char *name; int price; } Part;`, an array with turbo 900 and seat 300, and print `Total: $1200` with a loop.
    ''', ['Prints `Total: $1200`'],
        prog('typedef struct {\n    const char *name;\n    int price;\n} Part;\n\n' + MAIN('Part parts[] = {{"turbo", 900}, {"seat", 300}};\nint total = 0;\nfor (size_t i = 0; i < 2; i++) total += parts[i].price;\nprintf("Total: $%d\\n", total);')), ['c.structs'],
        [out('Prints `Total: $1200`', 'Total: $1200')], ['`.price` on each element.']),
], [('What does `->` do?', 'Accesses a struct field through a pointer.')])

lesson(2, 'Enums', 12, ['c.enums'], [
    teach('Named constants', '''
        ```c
        typedef enum { FLAG_GREEN, FLAG_YELLOW, FLAG_RED } Flag;
        const char *flag_action(Flag f) {
            switch (f) {
                case FLAG_GREEN:  return "race";
                case FLAG_YELLOW: return "slow";
                case FLAG_RED:    return "stop";
            }
            return "unknown";
        }
        ```

        Enums are just ints with names (0, 1, 2…). `-Wswitch` warns when a switch misses a value. Prefix names (`FLAG_`) since C has no namespaces.
    '''),
    cread('Enum values', [
        line('Flag f = FLAG_YELLOW;', ''),
        line('printf("%d %s\\n", f, flag_action(f));', '', ('What prints?', ['`1 slow`', '`2 slow`'], 0, '')),
    ], output='1 slow', pre=[line('typedef enum { FLAG_GREEN, FLAG_YELLOW, FLAG_RED } Flag;', ''),
                            line('const char *flag_action(Flag f) { switch (f) { case FLAG_GREEN: return "race"; case FLAG_YELLOW: return "slow"; case FLAG_RED: return "stop"; } return "unknown"; }', '')]),
    teach('Lookup tables', '''
        A string array indexed by the enum is a fast way to name values: `static const char *NAMES[] = {"green", "yellow", "red"};`. Add a `FLAG_COUNT` last member to size arrays.
    '''),
    cread('Name table', [
        line('for (int f = 0; f < FLAG_COUNT; f++) printf("%s ", FLAG_NAMES[f]);', ''),
        line('printf("\\n");', '', ('What prints?', ['`green yellow red`', '`0 1 2`'], 0, '')),
    ], output='green yellow red', pre=[line('typedef enum { FLAG_GREEN, FLAG_YELLOW, FLAG_RED, FLAG_COUNT } Flag;', ''), line('static const char *FLAG_NAMES[FLAG_COUNT] = {"green", "yellow", "red"};', '')]),
    quiz(
        ('What are C enum values underneath?', ['ints', 'strings'], 0, ''),
        ('Why prefix enum names like FLAG_?', ['C has no namespaces, so names could clash', 'Required syntax'], 0, ''),
    ),
    typealong('Gear modes', '''
        ```
        P: locked
        D: drive
        ```
    ''', ['c.enums', 'c.control'], [
        walk('Declare `typedef enum { GEAR_P, GEAR_R, GEAR_N, GEAR_D, GEAR_COUNT } Gear;` and a name table', '', '', 'typedef enum { GEAR_P, GEAR_R, GEAR_N, GEAR_D, GEAR_COUNT } Gear;\nstatic const char *GEAR_NAMES[GEAR_COUNT] = {"P", "R", "N", "D"};', '',
             [pattern('enum', r'typedef\s+enum', 'Declare the enum.')]),
        walk('Write `const char *describe(Gear g)` with a switch and print P and D', '', '', 'const char *describe(Gear g) {\n    switch (g) {\n        case GEAR_P: return "locked";\n        case GEAR_R: return "reverse";\n        case GEAR_N: return "neutral";\n        case GEAR_D: return "drive";\n        default: return "unknown";\n    }\n}\n\n' + MAIN('Gear show[] = {GEAR_P, GEAR_D};\nfor (size_t i = 0; i < 2; i++) printf("%s: %s\\n", GEAR_NAMES[show[i]], describe(show[i]));'), '',
             [out('gears', 'P: locked\nD: drive')]),
    ], start=head('stdio.h')),
    assignment('Tyre grip', '''
        Declare `typedef enum { TYRE_SOFT, TYRE_MEDIUM, TYRE_HARD } Tyre;` and `int grip(Tyre t)` returning 3, 2, 1. Print `grip(TYRE_SOFT) + grip(TYRE_HARD)`.
    ''', ['Prints `4`'],
        prog('typedef enum { TYRE_SOFT, TYRE_MEDIUM, TYRE_HARD } Tyre;\n\nint grip(Tyre t) {\n    switch (t) {\n        case TYRE_SOFT: return 3;\n        case TYRE_MEDIUM: return 2;\n        case TYRE_HARD: return 1;\n    }\n    return 0;\n}\n\n' + MAIN('printf("%d\\n", grip(TYRE_SOFT) + grip(TYRE_HARD));')), ['c.enums'],
        [out('Prints `4`', '4')], ['switch on t.']),
], [('How can you name enum values cheaply?', 'A const string array indexed by the enum.')])

lesson(3, 'Unions and tagged unions', 15, ['c.unions'], [
    teach('One of several types', '''
        A `union` stores different types in the **same** memory; only one is valid at a time. Pair it with an enum **tag** to know which:

        ```c
        typedef enum { R_TEMP, R_BOOST } Kind;
        typedef struct {
            Kind kind;
            union { int celsius; double bar; } as;
        } Reading;
        ```

        This is how C models variants (Rust enums and TS unions compile to similar layouts). Always check the tag before reading.
    '''),
    cread('Tagged union', [
        line('Reading rs[] = {{R_TEMP, {.celsius = 90}}, {R_BOOST, {.bar = 1.2}}};', ''),
        line('for (size_t i = 0; i < 2; i++) show(&rs[i]);', ''),
    ], output='90C\n1.2 bar', pre=[line('typedef enum { R_TEMP, R_BOOST } Kind;', ''), line('typedef struct { Kind kind; union { int celsius; double bar; } as; } Reading;', ''),
                                    line('void show(const Reading *r) { if (r->kind == R_TEMP) printf("%dC\\n", r->as.celsius); else printf("%.1f bar\\n", r->as.bar); }', '')]),
    teach('Size', '''
        A union is as big as its largest member. Reading a member other than the one last written gives the raw bytes reinterpreted: occasionally useful, usually a bug.
    '''),
    cread('sizeof a union', [
        line('printf("%zu\\n", sizeof(Value));', 'As big as the double.', ('What prints?', ['`8`', '`12`'], 0, '')),
    ], output='8', pre=[line('typedef union { int i; double d; char c; } Value;', '')]),
    quiz(
        ('How big is a union?', ['As big as its largest member', 'The sum of its members'], 0, ''),
        ('Why add a tag?', ['To know which member is valid', 'For alignment'], 0, ''),
    ),
    typealong('Payment events', '''
        ```
        paid $24
        refunded $9
        failed: card declined
        ```
    ''', ['c.unions', 'c.enums', 'c.structs'], [
        walk('Declare `typedef enum { EV_PAID, EV_REFUNDED, EV_FAILED } EvKind;` and `typedef struct { EvKind kind; union { int amount; const char *reason; } as; } Event;`', '', '',
             'typedef enum { EV_PAID, EV_REFUNDED, EV_FAILED } EvKind;\n\ntypedef struct {\n    EvKind kind;\n    union {\n        int amount;\n        const char *reason;\n    } as;\n} Event;', '',
             [pattern('union', r'union\s*\{', 'Use a union.')]),
        walk('Write `void describe(const Event *e)` switching on the tag; print three events', '', '', 'void describe(const Event *e) {\n    switch (e->kind) {\n        case EV_PAID: printf("paid $%d\\n", e->as.amount); break;\n        case EV_REFUNDED: printf("refunded $%d\\n", e->as.amount); break;\n        case EV_FAILED: printf("failed: %s\\n", e->as.reason); break;\n    }\n}\n\n' + MAIN('Event evs[] = {\n    {EV_PAID, {.amount = 24}},\n    {EV_REFUNDED, {.amount = 9}},\n    {EV_FAILED, {.reason = "card declined"}},\n};\nfor (size_t i = 0; i < 3; i++) describe(&evs[i]);'), '',
             [out('events', 'paid $24\nrefunded $9\nfailed: card declined')]),
    ], start=head('stdio.h')),
    assignment('Shape area', '''
        Declare a tagged union `Shape` with `SHAPE_CIRCLE` (radius) and `SHAPE_RECT` (w, h in a nested struct). Write `double area(const Shape *s)` and print the total for a circle r=1 and a rect 2×3 with `%.2f`.
    ''', ['Prints `9.14`'],
        prog('typedef enum { SHAPE_CIRCLE, SHAPE_RECT } ShapeKind;\n\ntypedef struct {\n    ShapeKind kind;\n    union {\n        double radius;\n        struct { double w, h; } rect;\n    } as;\n} Shape;\n\ndouble area(const Shape *s) {\n    if (s->kind == SHAPE_CIRCLE) return 3.14159265 * s->as.radius * s->as.radius;\n    return s->as.rect.w * s->as.rect.h;\n}\n\n' + MAIN('Shape shapes[] = {{SHAPE_CIRCLE, {.radius = 1}}, {SHAPE_RECT, {.rect = {2, 3}}}};\ndouble total = 0;\nfor (size_t i = 0; i < 2; i++) total += area(&shapes[i]);\nprintf("%.2f\\n", total);')), ['c.unions', 'c.enums'],
        [out('Prints `9.14`', '9.14')], ['Check the tag in area().']),
], [('What is a tagged union?', 'An enum tag plus a union, so you know which member is valid.')])
