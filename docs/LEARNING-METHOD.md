# The Learning Method

How we go from zero to advanced quickly *without* fooling ourselves.

## Principles

1. **Build to understand.** About 60% of the time goes to code. If you can't implement it, you don't understand it yet.
2. **Primary sources first.** Whitepapers, BIPs, EIPs, SIMDs and specs are the truth. Books, blogs and AI explain them, and can be wrong.
3. **Test vectors are the referee.** Every from-scratch primitive must pass official vectors (BIP32/39/340, NIST, ethereum/tests, RFC 8032…).
4. **Explain it back.** A concept counts as learned when you can explain it from memory to a smart beginner (the Feynman technique).
5. **Byte-level or it didn't happen.** For every protocol object (tx, block, message), decode one real example by hand at least once.
6. **Ship daily.** Commit and push every study day. The repo is your proof of work.

## The daily loop (5–7 h)

| Step | Time | What you do |
|---|---|---|
| 1. Warm-up | 15 min | Re-read yesterday's journal. AI quizzes you on 10 questions from earlier phases (spaced repetition). |
| 2. Prime | 45–60 min | Read the primary source section for today. Ask AI to explain it at 3 levels (see prompts). |
| 3. Build | 3–4 h | Implement today's milestone. Write tests first, using official vectors. |
| 4. Break it | 30 min | Attack your own code: edge cases, malformed input, adversarial peers. Ask AI for nasty test cases. |
| 5. Explain back | 30 min | Write `notes/<phase>/<concept>.md` in your own words. AI grades it and points out gaps. |
| 6. Ship | 15 min | Journal entry, glossary terms, update PROGRESS.md, commit and push. |

**Weekly review day (every 6th–7th day):** re-derive key ideas on paper from memory, run the
phase checkpoint, refactor the week's code, and produce one **visual artifact** (diagram or
explainer) into `artifacts/`.

## The AI prompt playbook

Copy and adapt these. Always say what phase you're in and what you already know.

**Explain at 3 levels**
> Explain {concept} at three levels: (1) a 5-sentence intuition with an analogy, (2) an engineer's
> explanation with the data structures and algorithms, (3) spec level, citing the exact
> BIP/EIP/paper sections I should read. Then list 3 common misconceptions.

**Socratic tutor** (best for hard topics)
> Teach me {concept} Socratically. Ask one question at a time, wait for my answer, correct me
> precisely, and only move on when I've got it. Don't give the answer unless I'm stuck twice.

**Byte-by-byte walkthrough**
> Here's a raw {transaction/block/message} in hex: {hex}. Walk me through every field byte by
> byte: offset, length, encoding (endianness, varint), and meaning. Flag anything unusual.

**Quiz me (spaced repetition)**
> Quiz me with 10 questions mixing today's topic and earlier phases ({list}). Make 3 of them
> "predict what happens if…" questions. Grade strictly and explain my mistakes.

**Find the hole in my understanding**
> Here's my explanation of {concept}: {text}. Find every inaccuracy, vague hand-wave, and
> missing edge case. Be a harsh reviewer.

**Code review like a protocol engineer**
> Review this code like a Bitcoin Core / Solana / security reviewer: correctness against the
> spec, consensus-critical edge cases, DoS vectors, malleability, integer overflow, and missing
> tests. Don't rewrite it; list issues by severity.

**Hint, don't solve**
> I'm stuck implementing {thing}. Here's my code and the failing test. Give me the smallest hint
> that unblocks me, not the solution.

## Rules for working with AI

- **You write the core.** For from-scratch projects (crypto, Bitcoin, minichain, EVM) you type the
  logic. AI reviews, hints and generates test harnesses, boilerplate and tooling.
- **Verify every constant, opcode and BIP number** against the source. Log every AI mistake you
  catch in `notes/ai-corrections.md`. Catching them is part of the skill.
- **Ask "what changed recently?"** at the start of each phase. This space moves fast (Solana
  Alpenglow, Monero FCMP++, Bitcoin mempool policy, Ethereum upgrades). Confirm the answer
  against the project's own docs and release notes.
- **Never share secrets** with AI tools. Regtest keys only.

## Definition of Done (per phase)

- [ ] All ★ projects pass their tests and have a README (what, why, how to run, what I learned)
- [ ] Checkpoint questions answered from memory, with answers in `notes/<phase>/checkpoint.md`
- [ ] Concept notes written; new terms added to the glossary
- [ ] At least one visual artifact in `artifacts/`
- [ ] Journal entries for every day; PROGRESS.md updated; pushed
- [ ] Git tag: `git tag phase-NN-done && git push --tags`

## Repo conventions

- **Commits:** `p03: implement point addition on secp256k1`, `notes(05): taproot script path`,
  `journal: 2026-12-08`.
- **Projects:** `projects/pNN-short-name/` (e.g. `projects/p03-ecc/`). Libraries that grow across
  phases (like `pybtc`) live in one folder and the phase numbers go in the commit messages.
- **Notes:** `notes/NN-phase-name/concept.md`. Short, in your own words, with one diagram if possible.
- **Artifacts:** `artifacts/NN-name.{html,png,svg,pcapng,md}`.
