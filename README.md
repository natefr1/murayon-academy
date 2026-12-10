# MURAYON Academy

A slow, step-by-step coding academy for the MK1 languages (and SVL). Native desktop app built with Tauri: a Rust core that runs and checks your code, and a light React UI. The code editor (Monaco, the same one MURAYON Studio uses) only loads on coding screens.

## How a lesson works

Every lesson teaches one small idea, in this order:

1. **Teach**: a short explanation (120 words max).
2. **Read along**: real code, explained line by line, with "what will this show?" questions.
3. Teach + read along again for the second half of the idea.
4. **Quiz**.
5. **Type along**: you write the program one line at a time. Each step says what to do and *why*, gives a hint, and checks your line. "Show me" only appears after two tries.
6. **Assignment**: the same shape as the walkthrough, using exactly what was taught. Nothing more.

The content checker enforces that last rule: an assignment may only use concepts the walkthrough used, and every walkthrough line must pass while the file before it fails.

## Develop

```bash
npm ci --prefix app
npm run dev              # run the app
npm test                 # Rust tests
npm run content:check    # verify every lesson with the real toolchains
npm run bump -- 0.2.1    # set the version everywhere
```

Lessons live in `academy-content/<course>/lessons/*.json`; concept names in `academy-content/<course>/concepts.json`.

## Release and updates

Actions -> Release -> Run workflow builds the Windows and Linux installers and publishes them to `natefr1/murayon-academy-releases`. Installed apps check `latest.json` there on launch and show an Update now / Skip / Later popup.

Secrets: `RELEASES_TOKEN`, `TAURI_SIGNING_PRIVATE_KEY`, `TAURI_SIGNING_PRIVATE_KEY_PASSWORD`. The public half of the signing key goes in `app/src-tauri/tauri.conf.json` (`plugins.updater.pubkey`).
