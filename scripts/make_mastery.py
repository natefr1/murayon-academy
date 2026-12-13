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
    cert('math-precalculus', 'Pre-Calculus Mathematics', 'math', 'intermediate',
         'Algebra II, geometry, trigonometry and precalculus: functions, exponentials, complex numbers, spatial reasoning.',
         ['math140', 'math150', 'math160', 'math200'],
         [sec('Written calculation', 'drill', ['math140', 'math150', 'math160', 'math200'], 24), sec('Concepts', 'quiz', ['math140', 'math150', 'math160', 'math200'], 12, False),
          sec('Computational labs', 'assignment', ['math140', 'math150', 'math160', 'math200'], 5)], 85, 80, 120),
    cert('math-calculus', 'Calculus', 'math', 'advanced',
         'Single-variable and multivariable calculus, from limits to the divergence theorem.',
         ['math210', 'math220', 'math230'],
         [sec('Written calculation', 'drill', ['math210', 'math220', 'math230'], 24), sec('Concepts', 'quiz', ['math210', 'math220', 'math230'], 12, False),
          sec('Computational labs', 'assignment', ['math210', 'math220', 'math230'], 5)], 90, 85, 150),
    cert('math-linear-discrete', 'Linear Algebra and Discrete Mathematics', 'math', 'advanced',
         'Matrices, eigenvalues and decompositions; logic, proof, combinatorics and graphs.',
         ['math240', 'math250'],
         [sec('Written calculation', 'drill', ['math240', 'math250'], 20), sec('Concepts', 'quiz', ['math240', 'math250'], 10, False),
          sec('Computational labs', 'assignment', ['math240', 'math250'], 4)], 90, 85, 120),
    cert('math-probability-statistics', 'Probability and Statistics', 'math', 'advanced',
         'Probability models, simulation, inference, regression and honest data analysis.',
         ['math260', 'math270'],
         [sec('Written calculation', 'drill', ['math260', 'math270'], 20), sec('Concepts', 'quiz', ['math260', 'math270'], 10, False),
          sec('Computational labs', 'assignment', ['math260', 'math270'], 4)], 90, 85, 120),
    cert('math-applied', 'Applied and Computational Mathematics', 'math', 'professional',
         'Differential equations, numerical methods, optimization and engineering mathematics.',
         ['math300', 'math310', 'math320', 'math330'],
         [sec('Written calculation', 'drill', ['math300', 'math310', 'math320', 'math330'], 24), sec('Concepts', 'quiz', ['math300', 'math310', 'math320', 'math330'], 12, False),
          sec('Computational labs', 'assignment', ['math300', 'math310', 'math320', 'math330'], 6)], 90, 85, 180),
    cert('math-quant', 'Quantitative Finance Mathematics', 'math', 'professional',
         'Time value, risk, sizing, option pricing, simulation and honest backtesting. Educational simulations only.',
         ['math340'],
         [sec('Written calculation', 'drill', ['math340'], 15), sec('Concepts', 'quiz', ['math340'], 8, False),
          sec('Computational labs', 'assignment', ['math340'], 4)], 90, 85, 90),
    cert('math-ai', 'Mathematics for AI', 'math', 'professional',
         'Embeddings, optimization, backpropagation, information theory and attention, built from scratch.',
         ['math350'],
         [sec('Written calculation', 'drill', ['math350'], 15), sec('Concepts', 'quiz', ['math350'], 8, False),
          sec('Computational labs', 'assignment', ['math350'], 4)], 90, 85, 90),
    cert('math-mastery', 'Mathematics Mastery', 'math', 'mastery',
         'The whole mathematics sequence, arithmetic to mathematics for AI, held to mastery standards and re-tested after 30 days.',
         ['math100', 'math110', 'math120', 'math130', 'math140', 'math150', 'math160', 'math200', 'math210', 'math220', 'math230', 'math240', 'math250', 'math260', 'math270', 'math300', 'math310', 'math320', 'math330', 'math340', 'math350'],
         [sec('Written calculation', 'drill', ['math140', 'math160', 'math200', 'math210', 'math220', 'math230', 'math240', 'math260', 'math300'], 40),
          sec('Concepts', 'quiz', ['math250', 'math270', 'math310', 'math320', 'math330', 'math350'], 16),
          sec('Computational labs', 'assignment', ['math210', 'math220', 'math240', 'math300', 'math310', 'math350'], 8)], 95, 90, 240, 30, True),
    cert('physics-mechanics', 'Classical Mechanics', 'physics', 'advanced',
         'Kinematics, forces, energy, momentum, rotation and oscillation, with simulations you can audit.',
         ['phy100'],
         [sec('Written calculation', 'drill', ['phy100'], 15), sec('Concepts', 'quiz', ['phy100'], 8, False),
          sec('Simulation labs', 'assignment', ['phy100'], 4)], 90, 85, 90),
    cert('physics-em', 'Electricity and Magnetism', 'physics', 'advanced',
         'Fields, circuits, induction, machines and AC analysis.',
         ['phy200'],
         [sec('Written calculation', 'drill', ['phy200'], 15), sec('Concepts', 'quiz', ['phy200'], 8, False),
          sec('Simulation labs', 'assignment', ['phy200'], 4)], 90, 85, 90),
    cert('physics-thermal-fluids', 'Thermal and Fluid Systems', 'physics', 'professional',
         'Thermodynamics, heat transfer, fluid mechanics and computational fluid basics.',
         ['phy210', 'phy220'],
         [sec('Written calculation', 'drill', ['phy210', 'phy220'], 20), sec('Concepts', 'quiz', ['phy210', 'phy220'], 10, False),
          sec('Simulation labs', 'assignment', ['phy210', 'phy220'], 5)], 90, 85, 120),
    cert('physics-waves', 'Waves, Acoustics and Optics', 'physics', 'advanced',
         'Waves, sound, light, optical systems and signal analysis.',
         ['phy230'],
         [sec('Written calculation', 'drill', ['phy230'], 15), sec('Concepts', 'quiz', ['phy230'], 8, False),
          sec('Signal labs', 'assignment', ['phy230'], 4)], 90, 85, 90),
    cert('physics-mastery', 'Physics Mastery', 'physics', 'mastery',
         'All five physics courses held to mastery standards and re-tested after 30 days.',
         ['phy100', 'phy200', 'phy210', 'phy220', 'phy230'],
         [sec('Written calculation', 'drill', ['phy100', 'phy200', 'phy210', 'phy220', 'phy230'], 30),
          sec('Concepts', 'quiz', ['phy100', 'phy200', 'phy210', 'phy220', 'phy230'], 12),
          sec('Simulation labs', 'assignment', ['phy100', 'phy200', 'phy210', 'phy220', 'phy230'], 6)], 95, 90, 180, 30, True),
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
         'planned': ['Git and Linux (covered inside Bash and Foundations)']},
        {'id': 2, 'months': [3, 4], 'title': 'Professional development',
         'courses': ['math140', 'math150', 'math160', 'math200', 'javascript', 'typescript', 'html', 'css', 'interview'],
         'planned': ['Backend engineering']},
        {'id': 3, 'months': [5, 6], 'title': 'Systems and mathematics',
         'courses': ['math210', 'math220', 'math240', 'math250', 'math260', 'phy100', 'c', 'cpp', 'cs'],
         'planned': []},
        {'id': 4, 'months': [7, 8], 'title': 'Advanced technical reasoning',
         'courses': ['math230', 'math270', 'math300', 'math310', 'phy200', 'phy210', 'rust', 'java', 'debugging'],
         'planned': ['Distributed systems']},
        {'id': 5, 'months': [9, 10], 'title': 'Integration and specialization',
         'courses': ['math320', 'math330', 'math340', 'math350', 'phy220', 'phy230', 'swift', 'lua', 'svl'],
         'planned': ['Compiler engineering', 'Robotics', 'Engineering courses (statics, materials, circuits, mechanisms)']},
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
