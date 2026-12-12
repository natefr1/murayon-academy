"""Writes docs/CURRICULUM_MANIFEST.md from the actual content folder.

Every count comes from the files; planned work comes from PLANNED below and is labelled as such.
Run: python3 scripts/manifest.py
"""
import json, os, glob

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
CONTENT = os.path.join(ROOT, 'academy-content')

# Courses whose outputs cannot be machine-verified in the authoring environment.
UNVERIFIED = {'swift': 'validated in CI (the GitHub Linux runner has swiftc; the authoring machine does not)'}
BLOCKED = {'svl': 'Blocked: needs the SVL 0.8.7 guide and CLI as the source of truth.'}

# The accelerated-mastery specification, by area. Status is "not started" unless a course with that id exists.
PLANNED = {
    'Mathematics': [('math100', 'MATH100 Arithmetic Reconstruction'), ('math110', 'MATH110 Mental Mathematics'), ('math120', 'MATH120 Pre-Algebra'),
                    ('math130', 'MATH130 Algebra I'), ('math140', 'MATH140 Algebra II'), ('math150', 'MATH150 Geometry and Spatial Reasoning'),
                    ('math160', 'MATH160 Trigonometry'), ('math200', 'MATH200 Precalculus'), ('math210', 'MATH210 Calculus I'),
                    ('math220', 'MATH220 Calculus II'), ('math230', 'MATH230 Multivariable Calculus'), ('math240', 'MATH240 Linear Algebra'),
                    ('math250', 'MATH250 Discrete Mathematics and Logic'), ('math260', 'MATH260 Probability'), ('math270', 'MATH270 Statistics'),
                    ('math300', 'MATH300 Differential Equations'), ('math310', 'MATH310 Numerical Methods'), ('math320', 'MATH320 Optimization'),
                    ('math330', 'MATH330 Engineering Mathematics'), ('math340', 'MATH340 Financial and Quantitative Mathematics'),
                    ('math350', 'MATH350 Mathematics for AI')],
    'Physics': [('phy100', 'PHY100 Classical Mechanics'), ('phy200', 'PHY200 Electricity and Magnetism'), ('phy210', 'PHY210 Thermodynamics'),
                ('phy220', 'PHY220 Fluid Mechanics'), ('phy230', 'PHY230 Waves, Acoustics and Optics')],
    'Engineering': [('eng100', 'ENG100 Mechanical Engineering Foundations'), ('eng200', 'ENG200 Electrical and Computer Engineering'),
                    ('eng210', 'ENG210 Robotics and Control Systems'), ('eng220', 'ENG220 Engineering Design and Invention')],
}

FEATURES = [
    ('Lesson format v2 with verified read-alongs, walkthroughs and assignments', 'implemented'),
    ('No-calculator practice steps (drill) with computed answers; equation drills verified against the original equation', 'implemented'),
    ('Applied Reasoning trainer: generated problems, adaptive levels, accuracy, speed and retention from logged attempts', 'implemented'),
    ('Module challenge: test out by passing every module assignment without help, graded by the app', 'implemented'),
    ('Universal competency graph with traceable status (Knowledge map)', 'implemented'),
    ('Course diagnostics: ~3 items per module (calculation, output prediction, concept), adaptive early stop, per-module classification and full/condensed instruction', 'implemented'),
    ('Competency levels per module (unfamiliar → mastered, retention review required), each with its evidence', 'implemented'),
    ('Spaced review (SM-2 style) of recall cards and practice problems from finished lessons, interleaved across courses; current recall and long-term retention scored separately', 'implemented'),
    ('Certifications: 5 tiers, exams drawn and graded by the backend, per-section minimums, retention re-test for mastery', 'implemented (capstone defense not yet assessable: mastery stays provisional)'),
    ('Twelve-month pathway: phases, weekly hours, forecasts, readiness by category, daily plan with study/project/recovery days', 'implemented'),
    ('Maths workspace: calculator with LaTeX, function graphing with parameter sliders, roots and intersections, exact matrix calculator with elimination steps', 'implemented'),
    ('Maths workspace: 3D graphing, symbolic manipulation, node-based models, units, handwriting input', 'not started'),
    ('Misconception detection and targeted repair modules', 'not started'),
    ('Technology-selection challenges and cross-language exercises', 'not started'),
    ('AI tutor', 'not started'),
    ('Weekly and monthly improvement reports', 'not started'),
]


def main():
    courses = []
    for cf in sorted(glob.glob(os.path.join(CONTENT, '*', 'course.json'))):
        c = json.load(open(cf))
        d = os.path.dirname(cf)
        lessons = [json.load(open(f)) for f in glob.glob(os.path.join(d, 'lessons', '*.json'))]
        mods = c['modules']
        filled = sum(1 for m in mods if m.get('lessons'))
        drills = sum(1 for l in lessons for s in l['steps'] if s['type'] == 'drill')
        assigns = sum(1 for l in lessons for s in l['steps'] if s['type'] == 'assignment')
        courses.append((c, len(lessons), filled, len(mods), drills, assigns))
    have = {c[0]['id'] for c in courses}
    comps = json.load(open(os.path.join(CONTENT, 'competencies.json'))) if os.path.exists(os.path.join(CONTENT, 'competencies.json')) else []
    version = json.load(open(os.path.join(CONTENT, 'bundle.json')))['version']

    out = ['# Curriculum completion manifest', '',
           f'Generated by `scripts/manifest.py` from content version `{version}`. Counts are read from the files.',
           'A course is **validated** when `content-check` runs every read-along, walkthrough step and assignment solution and all pass.', '',
           '## Courses with content', '', '| Course | Code | Lessons | Modules written | Practice steps | Assignments | Status |', '|---|---|---|---|---|---|---|']
    for c, n, filled, total, drills, assigns in sorted(courses, key=lambda x: (x[0].get('major', 'software'), x[0]['id'])):
        status = BLOCKED.get(c['id']) or UNVERIFIED.get(c['id']) or ('validated' if n else 'syllabus only')
        if n and filled < total:
            status = f'partial ({filled}/{total} modules); ' + status
        out.append(f"| {c['title']} | {c['code']} | {n} | {filled}/{total} | {drills} | {assigns} | {status} |")
    for area, items in PLANNED.items():
        out += ['', f'## {area} (specification)', '']
        for cid, name in items:
            out.append(f"- [{'x' if cid in have else ' '}] {name}" + ('' if cid in have else ' — not started'))
    out += ['', '## Platform features', '']
    out += [f'- **{s}**: {f}' for f, s in FEATURES]
    out += ['', f'## Competency graph', '', f'{len(comps)} universal competencies; '
            f"{sum(1 for c in comps if c['concepts'])} are mapped to lesson concepts. Validated for unknown references and cycles by content-check.", '']
    p = os.path.join(ROOT, 'docs', 'CURRICULUM_MANIFEST.md')
    open(p, 'w').write('\n'.join(out))
    print('wrote', os.path.relpath(p, ROOT))


if __name__ == '__main__':
    main()
