#!/usr/bin/env bash
# Usage: authoring/ship.sh 0.2.3 "message"  -> regenerate, verify, bump, commit, push (release is automatic)
set -euo pipefail
cd "$(dirname "$0")/.."
for g in authoring/v2_python.py authoring/v2_javascript.py authoring/v2_typescript.py authoring/v2_cpp.py authoring/v2_java.py authoring/v2_rust.py authoring/v2_c.py authoring/v2_bash.py authoring/v2_lua.py authoring/v2_foundations.py authoring/v2_debugging.py authoring/v2_interview.py authoring/v2_sql.py authoring/v2_html.py authoring/v2_css.py authoring/v2_cs.py authoring/v2_swift.py authoring/v2_math*.py authoring/v2_phy*.py; do [ -n "$(ls authoring/$(sed -n "s/.*setup([^,]*, *.\([a-z0-9]*\).*/\1/p" "$g") 2>/dev/null)" ] || continue; python3 "$g"; done
python3 scripts/make_mastery.py
cargo run -q --manifest-path app/src-tauri/Cargo.toml --bin content-check -- academy-content | tail -2
node scripts/bump.mjs "$1"
echo "{\"version\": \"$(date -u +%Y.%m.%d)-$1\"}" > academy-content/bundle.json
python3 scripts/manifest.py
cargo build -q --manifest-path app/src-tauri/Cargo.toml
git add -A
git -c user.name="Nathan Muraya" -c user.email="natefr1@users.noreply.github.com" commit -qm "$1: $2"
git -c push.negotiate=true push -q origin main
git log --oneline -1
