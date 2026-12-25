# 🦉 Mock Tests

**Live:** https://priyabrata.fun/mock-tests-2

An installable, exam-style mock-test web app I built for my own banking-exam
preparation — reasoning puzzle sets, current-affairs tests and revision drills,
usable like an app from the browser.

## Features
- Exam-style interface: question palette, mark-for-review, +1 / −0.25 scoring
- Timer you control (it never starts by itself); silent per-question time tracking
- Pause and resume the same attempt across devices, time carries over
- Performance view, mistake review, and auto-generated revision tests built from
  the questions you found tough (wrong, skipped, marked, unattempted or slow)
- "Watch solution" jumps to the source class video at that question's timestamp
- Liquid-glass UI, day/dark modes, haptic feedback, works offline as a PWA

## Tech
- Single-file HTML/CSS/JavaScript front end, deployed on Vercel
- Google Apps Script + Google Sheets as a lightweight server/database for
  accounts, attempts and to-dos (endpoint kept private)
- Python build/fix scripts that assemble tests from structured JSON

## What's in this repo
A cleaned showcase: architecture notes and a representative UI script.
The full question bank, answer keys, backend endpoint and user data are
deliberately **not** public — they live in a private repository.

## Structure
```
docs/ARCHITECTURE.md   how the app is put together
examples/              representative, sanitized code
```
