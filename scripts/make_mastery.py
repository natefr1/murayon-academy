"""Writes academy-content/certifications.json and pathway.json.

Certifications are academy-issued and are not accredited qualifications. Thresholds follow the
mastery specification: higher tiers need higher overall scores, every critical section has its own
minimum, and mastery needs 95% overall, 90% per critical section, a retention re-test and a capstone
defense (which the app cannot assess yet, so mastery stays "defense pending").
Run: python3 scripts/make_mastery.py
"""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'academy-content')

LANGS = {
    'python': 'Python', 'javascript': 'JavaScript', 'typescript': 'TypeScript', 'cpp': 'C++', 'java': 'Java',
    'rust': 'Rust', 'c': 'C', 'bash': 'Bash', 'lua': 'Lua', 'sql': 'SQL', 'html': 'HTML', 'css': 'CSS', 'swift': 'Swift',
}


def sec(name, kind, courses, count, critical=True):
    return {'name': name, 'kind': kind, 'courses': courses, 'count': count, 'critical': critical}


def cert(id, title, subject, tier, description, courses, sections, passing, critical_min, minutes, retention_days=0, defense=False):
    return {'id': id, 'title': title, 'subject': subject, 'tier': tier, 'description': description, 'courses': courses,
            'sections': sections, 'pass': passing, 'criticalMin': critical_min, 'minutes': minutes,
            'retentionDays': retention_days, 'requiresDefense': defense}


certs = [
    cert('math-foundation', 'Numerical Fluency', 'math', 'foundation',
         'Arithmetic and mental calculation without a calculator, plus short Python labs.',
         ['math100', 'math110'],
         [sec('No-calculator calculation', 'drill', ['math100', 'math110'], 20), sec('Concepts', 'quiz', ['math100', 'math110'], 10, False),
          sec('Computational labs', 'assignment', ['math100', 'math110'], 3)], 80, 75, 75),
    cert('math-intermediate', 'Algebraic Reasoning', 'math', 'intermediate',
         'Expressions, equations, inequalities, systems and quadratics, by hand and in code.',
         ['math120', 'math130'],
         [sec('Written calculation', 'drill', ['math120', 'math130'], 20), sec('Concepts', 'quiz', ['math120', 'math130'], 10, False),
          sec('Computational labs', 'assignment', ['math120', 'math130'], 4)], 85, 80, 90),
    cert('math-foundations-mastery', 'Mathematical Foundations Mastery', 'math', 'mastery',
         'Everything from arithmetic through Algebra I, held to mastery standards and re-tested after 30 days.',
         ['math100', 'math110', 'math120', 'math130'],
         [sec('No-calculator calculation', 'drill', ['math100', 'math110', 'math120', 'math130'], 30),
          sec('Computational labs', 'assignment', ['math100', 'math110', 'math120', 'math130'], 6)], 95, 90, 150, 30, True),
    cert('prog-foundation', 'Programming Foundations', 'programming', 'foundation',
         'Language-independent programming: state, control flow, functions, data and debugging.',
         ['foundations'],
         [sec('Concepts', 'quiz', ['foundations'], 10, False), sec('Independent programming', 'assignment', ['foundations'], 4)], 80, 75, 60),
    cert('cs-advanced', 'Computer Science', 'cs', 'advanced',
         'Data structures, algorithms, complexity and systems, demonstrated in code.',
         ['cs'],
         [sec('Concepts', 'quiz', ['cs'], 12, False), sec('Implementation', 'assignment', ['cs'], 6)], 90, 85, 120),
    cert('interview-professional', 'Technical Interview Readiness', 'cs', 'professional',
         'Unseen interview-style problems solved independently.',
         ['interview', 'debugging'],
         [sec('Problem solving', 'assignment', ['interview'], 5), sec('Debugging', 'assignment', ['debugging'], 3)], 85, 80, 120),
]
for cid, name in LANGS.items():
    certs.append(cert(f'{cid}-professional', f'{name} Professional', 'programming', 'professional',
                      f'Independent {name} programming across the whole course, graded by the app\'s checker.',
                      [cid], [sec('Concepts', 'quiz', [cid], 10, False), sec('Independent programming', 'assignment', [cid], 6)], 90, 85, 120))

json.dump(certs, open(os.path.join(ROOT, 'certifications.json'), 'w'), indent=2, ensure_ascii=False)

# Phases from the specification. `courses` are course ids; `planned` are topics with no course yet.
pathway = {
    'title': 'Twelve-month transformation',
    'note': 'Phases are scheduling targets, not mastery deadlines. If you fall behind, the plan reorders; exam standards never drop.',
    'phases': [
        {'id': 1, 'months': [1, 2], 'title': 'Rebuild and accelerate',
         'courses': ['math100', 'math110', 'math120', 'math130', 'foundations', 'python', 'bash', 'sql'],
         'planned': ['Git and Linux (covered inside Bash and Foundations)', 'Basic algorithms']},
        {'id': 2, 'months': [3, 4], 'title': 'Professional development',
         'courses': ['javascript', 'typescript', 'html', 'css', 'interview'],
         'planned': ['Backend engineering', 'Geometry', 'Trigonometry', 'Precalculus', 'Calculus fundamentals']},
        {'id': 3, 'months': [5, 6], 'title': 'Systems and mathematics',
         'courses': ['c', 'cpp', 'cs'],
         'planned': ['Calculus I and II', 'Linear algebra', 'Probability', 'Classical mechanics']},
        {'id': 4, 'months': [7, 8], 'title': 'Advanced technical reasoning',
         'courses': ['rust', 'java', 'debugging'],
         'planned': ['Distributed systems', 'Statistics', 'Multivariable calculus', 'Differential equations', 'Numerical methods', 'Electricity and magnetism', 'Thermal systems']},
        {'id': 5, 'months': [9, 10], 'title': 'Integration and specialization',
         'courses': ['swift', 'lua', 'svl'],
         'planned': ['Compiler engineering', 'Mathematics for AI', 'Optimization', 'Engineering mathematics', 'Robotics', 'Scientific computing']},
        {'id': 6, 'months': [11, 12], 'title': 'Independent engineering',
         'courses': [],
         'planned': ['Flagship projects', 'Certification examinations', 'Engineering design', 'Portfolio refinement', 'Interdisciplinary challenges']},
    ],
    # Minutes of a six-hour day from the specification; scaled to your daily time.
    'day': [
        {'block': 'Mental mathematics', 'minutes': 20, 'kind': 'reasoning'},
        {'block': 'Knowledge retrieval', 'minutes': 20, 'kind': 'review'},
        {'block': 'Mathematics', 'minutes': 70, 'kind': 'math'},
        {'block': 'Programming', 'minutes': 70, 'kind': 'programming'},
        {'block': 'Debugging or algorithms', 'minutes': 30, 'kind': 'debugging'},
        {'block': 'Engineering project', 'minutes': 100, 'kind': 'project'},
        {'block': 'Assessment and reflection', 'minutes': 30, 'kind': 'assessment'},
    ],
}
json.dump(pathway, open(os.path.join(ROOT, 'pathway.json'), 'w'), indent=2, ensure_ascii=False)
print(len(certs), 'certifications; pathway with', len(pathway['phases']), 'phases')
