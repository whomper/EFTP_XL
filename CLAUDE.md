# Notes for working on EFTP_XL

- **Releases carry the program.** `bin/` and `dist/` are build output,
  never committed. `VERSION` in `ASM/EFTPXL.M65` holds the last release
  (every build shows `x.y`; there is no -dev label). A release:
  raise `VERSION` and the version in every source file's header,
  commit, push, then run the Release
  workflow on main with the notes; `.github/workflows/release.yml`
  (xl's) runs `make test` and `make dist`, tags vX.Y and publishes
  `EFTPXL.COM`, the disk `EFTPXL.ATR` (the sources and the program, so
  not `-SRC`; always this name), `AERA.FNT` and `EFTPTEST.ATR` (the
  test disk, with docs/TESTPLAN.TXT). Never reuse a number.
- **Talking with Erez** (decided 2026-12-12; AERA-Atari 494325fa, the
  guidelines' "Messages to the owner"). Write to him only when a
  milestone is reached (a release out, a phase done, a body of work
  finished), when an analysis has reached its conclusion (what was
  found, your assessment, what he should do), or when he has a
  decision to make, with a short context. No intermediate steps or
  progress logs ("started", "running", "committed to main, waits for
  the release", "patch sent to the AERA Orchestrator", "nothing needed
  from you"); that holds for the reply at the end of each turn too: a
  turn with no milestone, conclusion or decision ends without a
  message to him. A turn woken by a background task, a run's end, a
  monitor or another session's message that reaches none of those
  ends with no text at all: no "still running", "waiting for X" or
  "nothing needs your decision" line, never the same status line
  twice, no summary of what was just checked (AERA-Atari a29aa2d6).
  Work between milestones goes to the AERA Orchestrator, complete,
  with the evidence.
  **Who decides what** (decided 2026-10-31; the guidelines' "Who
  decides what"). Erez's part, put to him before the work as a
  decision with a short context:
  - new programs and ideas, their core capabilities, and how they
    work with the other programs;
  - the user experience: the look, the layout, the way through a
    task, the words, the icons, the defaults;
  - phases: work stays inside the phase he approved; at its end, one
    phase report (what it set out to do, what was done with the
    release links, what is left, the next phase as a proposal), and
    the next phase starts when he says so;
  - priorities and conflicts between programs or sessions (through
    the AERA Orchestrator, with its options and recommendation);
  - packages on the Pi and ports.

  How it is made is the team's, without asking: code, structure,
  shared code, tests, measurements, fixes, docs and releases inside
  an approved phase.
- **Push to `main` without asking** (decided 2026-10-18), once `make
  test` passes. A change to the docs alone (README, docs/, CLAUDE.md)
  takes the short path: pushed once it reads right, without `make
  test`.
- **Release without asking** (decided 2026-10-23; XL guidelines 1.2),
  **fewer releases, each carrying more** (decided 2026-11-26; AERA-Atari
  9da7632). Changes gather on `main` and go out together when a body of
  work is complete: the fixes known at the time and the phase's
  features, as one candidate through "No regressions" (below) and the
  AERA Orchestrator's family check, with the results sent to it first;
  no yes is needed. The one exception: a fault that loses or damages
  data, a security fault, or a crash or breakage that stops users
  working goes out on its own at once, with only that fix, and its notes
  say why. A fault a user reports is fixed with its test case but rides
  the next release unless it is one of those; so do the AERA
  Orchestrator's shared fixes, unless it names one as the exception.
  **Nothing known is left in a queue behind a release** (decided
  2026-11-26; AERA-Atari bf0b8d5, c8429a7): before release, fold in
  every known fault and pending item that can be done within a few days;
  the candidate message to the AERA Orchestrator lists what was left out
  and why, and a reported fault that is waiting goes into the release
  being prepared. After a release, give Erez the link in one line, with
  anything he has to do, and send the AERA Orchestrator the link. Roll
  back a bad release the same way, without asking. Erez's part ("Who
  decides what", above) still goes to him before the work; the release
  itself is not part of it. A change to the docs alone needs no release
  of its own: it goes out with the next one.
- **No regressions** (decided 2026-11-17; AERA-Atari a22574e): the
  software has users, so a release must not break any configuration
  or lose performance. A code candidate goes through:
  `make test`, eftpgate included; the atari800 runs on every machine
  and DOS EFTP_XL supports (XL and 800, BASIC on and off, SpartaDOS
  3.2 and DOS 2.5), MAC/65 included (the cartridge kept where the
  session can get it again, never in git); and the transfer timings
  against the last release, with nothing slower (`make timing`).
  Then send the AERA Orchestrator the candidate and the results before
  releasing. A fault a user reports becomes a test in the release
  that fixes it. **A feature ships whole** (decided 2026-12-06;
  AERA-Atari fc654ca): a body of work is never split across releases
  to get part of it out sooner; it goes out complete, with the fixes
  made meanwhile.
- **Only formal releases leave the build machine.** Erez gets vX.Y
  releases made by the Release workflow from `main`, nothing else: no
  test builds, no CI artifacts, no builds from a branch. Work lands on
  `main`; to try a fix on real hardware, release it. If a release
  doesn't work, roll back with a release: revert on `main`, release the
  next number, and run the Withdraw workflow
  (`.github/workflows/withdraw.yml`) on the bad ones: it puts a
  "Withdrawn: use vX.Y" notice at the top of their notes.
- **xl/ is the AERA 8-bit shared code and tools** (AERA-Atari, the
  `xl` branch; the rules are AERA-Atari's
  `standards/ATARI-XL-GUIDELINES.md`). It is read-only here: change it
  in AERA-Atari and bring it in with `tools/sync-xl.sh` (commit as
  AERA, as always). Something in xl/ that doesn't fit: tell the AERA
  Orchestrator, don't change the copy.
- **The program is Mac/65 source** in `ASM/` (NAME.M65, no line
  numbers in git), built here with `xl/tools/mac65.py` and on the
  Atari with MAC/65 1.01; both give the same bytes. The main file
  `EFTPXL.M65` is the only one with `.INCLUDE #D:NAME.M65` lines, its
  own files and xl's `AX*.M65` (AXEQU first). Labels of letters and
  digits, unique across all files; `*=*+n` for room; `[ ]` around an
  expression after `<` or `>`; a zero-page name defined before it is
  used; no TAB or `{ } ~ \`` (not ATASCII). `make atr` makes the disk
  (`xl/tools/atari_src.py`: numbered and tokenized, headers and sizes
  checked) and checks it gives the same program.
- **Comments** in the sources are short, in the usual Atari way: each
  file starts with the header `; NAME.M65 - EFTP_XL x.y`, a line on
  what is in it and the copyright line (`make atr` checks the name and
  version); each routine has a few lines on what it does, its inputs
  and `Exit:`; short end-of-line comments where the code doesn't say it
  itself. Comment lines fit 38 columns.
- **Test** with `make test` (xl's tests, then tools/test_sim.py: the real program on py65
  against pyftpdlib): all its checks pass before a push.
- **The README's pictures** are the real program in tools/sim.py:
  `tools/screenshots.py` takes them again (docs/screens); take them
  again when the screens change. 8 and 9 are from atari800.
- **The name** reads "AERA | Erez Yaary" wherever it is given: copyright
  lines (`Copyright (C) 2026 AERA | Erez Yaary`), the docs, and as the
  author of every commit:
  `git commit --author="AERA | Erez Yaary <yaary@me.com>"`, with Claude as
  the signing committer (AERA-Atari, `standards/GITHUB-IDENTITY.md`).

## Maintenance mode (decided 1 Nov 2026; changed 17 Nov 2026)

EFTP_XL is in maintenance mode while EWeb, EPDF and EPlay go to 1.0 (AERA-Atari, ATARI-XL-GUIDELINES.md, section 10). Until Erez ends it:
- No new features and no speed rounds of its own.
- Every family rule holds as for the focus apps (decided 17 Nov 2026). The AERA Orchestrator notifies EFTP_XL of each new or changed XL rule and each `xl/` fix: adopt the rule, or sync `xl/` with `tools/sync-xl.sh`, then run `make test` and the atari800 runs.
- Whether such a change needs a release is reviewed with Erez: send the AERA Orchestrator the candidate and what changed, and release when he says so.
- A fault that loses or damages data, a security fault, or a crash or breakage that stops users working (something outside included) gets a release of its own, at once, and its notes say why; other fixes ride the next release.
- Nothing runs in the background; the session waits for Erez or the AERA Orchestrator.
- Only Erez's explicit word ends this mode. The AERA Orchestrator passes it on.
