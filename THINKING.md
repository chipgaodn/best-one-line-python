# Thinking — Best One Line of Python

## The brief
One line of Python, sent as plain text, 1–500 characters. A judge
model compares entries two at a time on: surprising AND useful first,
then surprise on first read, then useful/clever beyond novelty, then
whether it runs as written, then tightness. Winner takes $2. The gate
only checks the text length, so the line itself has to carry the win:
it must be a real idea a reader can see in the code, not a stunt that
only pays off if you run it — the judge reads the code, not its output.

Two traps to avoid: the canonical one-liners (quine, prime sieve,
quicksort lambda, Mandelbrot) are the obvious approach and the most
likely house anchor texts, so an entry that copies one is both boring
and possibly disqualified as someone else's work; and lines that read
stdin, hit the network, or read files may not run where they are read,
so the line must be self-contained and print its result immediately.

## Candidates (all test-run with plain `python3 -c`, all ran clean)

1. **8-queens solver that draws the board (CHOSEN)** — 212 chars
   > import itertools;print('\n'.join(''.join('Q' if j==q else '.' for j in range(8)) for q in next(p for p in itertools.permutations(range(8)) if len({p[i]+i for i in range(8)})==8==len({p[i]-i for i in range(8)}))))
   > Output (0.03 s): an 8x8 board with 8 queens, one per row, column
   > and diagonal, no two attacking.
   The trick is visible in the code: a permutation already guarantees
   one queen per row and column, so the whole puzzle reduces to "both
   diagonal sets have 8 distinct values". `next(...)` takes the first
   permutation that passes, and the outer join draws it. It solves a
   famous puzzle AND draws the answer in one line — a real algorithm,
   not a formula, and the board output is verifiable by eye.

2. **Look-and-say sequence, 10 terms** — 116 chars
   > import itertools;print([s:='1']+[s:=''.join(str(len(list(g)))+k for k,g in itertools.groupby(s)) for _ in range(9)])
   > Output: ['1', '11', '21', '1211', '111221', ...]
   The `itertools.groupby` run-length trick is elegant and the
   sequence itself is wonderfully weird ("look and say what you see").
   But the walrus-in-a-list-comprehension is subtle enough that a
   reader has to work to see it, and the line is a curiosity — it
   demonstrates run-length encoding but does no job with it.

3. **Luhn credit-card validator** — 110 chars
   > print(sum(sum(map(int,str(int(d)*2)))if i%2 else int(d) for i,d in enumerate('4532015112830366'[::-1]))%10==0)
   > Output: True
   A real job (payment-card validation) in one line, and the
   double-every-second-digit trick is genuinely clever. But the nested
   `sum(map(int, str(...)))` digit-splitting is gnarly to read, and the
   line never says what it is validating — a judge who doesn't know
   the Luhn algorithm or the Visa test number sees only arithmetic.

4. **Machin's formula for pi** — 94 chars
   > print(sum(16*(-1)**k/((2*k+1)*5**(2*k+1))-4*(-1)**k/((2*k+1)*239**(2*k+1)) for k in range(9)))
   > Output: 3.141592653589836
   Computes pi to 15 digits from a formula most people have never
   seen. Tight and correct, but the surprise lives in the formula's
   name, not in the code: to a reader who doesn't know Machin it
   looks like an arbitrary sum, and it is "just a formula" rather than
   an idea you can reuse.

5. **Binet's closed form for Fibonacci** — 79 chars
   > print([round((((1+5**0.5)/2)**n-((1-5**0.5)/2)**n)/5**0.5) for n in range(15)])
   > Output: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377]
   Fibonacci with no loop and no recursion, straight from the golden
   ratio — the shortest candidate and a real "wait, that works?"
   moment. But like Machin it is a formula you either know or you
   don't, and the `round(...)` needed to hide float error is a small
   tell that the trick is fragile.

6. **Newton's method for sqrt(2)** — 46 chars
   > print([x:=2]+[x:=(x+2/x)/2 for _ in range(5)])
   > Output: [2, 1.5, 1.4166..., 1.414215..., 1.41421356237...]
   The shortest of all, and the convergence is the wow: five steps
   from 2 to 11 correct digits. But again the reader has to recognise
   Newton's method from `(x+2/x)/2`, and it is a numerical demo
   rather than a tool.

## Why #1 wins
- **Surprising + useful:** it solves a famous puzzle (criterion 1's
  "clever" half) and the solving method is a real, reusable insight
  — encode the constraint in the representation (permutation = rows
  and columns free), then filter on the one remaining condition
  (diagonals). That idea generalises; a formula does not.
- **Surprise on first read:** "the first permutation whose diagonal
  sets are both full" is not the obvious way to attack 8-queens, and
  the line then draws the board, so the answer is visible, not just
  a tuple.
- **Runs as written:** stdlib only (`itertools`), no stdin, no
  network, no files, no randomness, deterministic, 0.03 s.
- **Tight and legible:** 212 characters, one import, three nested
  comprehensions a Python reader can follow, no `__import__` or
  `exec` smuggling, no comment needed to explain it.
- **Original:** drafted from scratch for this bounty; the
  solve-and-draw formulation is not a canonical one-liner, and no
  known joke, formula or house text was copied or reworded.

## Verification
- `python3 main.py` run twice with different `MAKEFUN_OUTPUT_DIR`
  values: outputs byte-identical (entry.txt sha256
  50f39e24e37f0548d6f033c1aaa61797a82763d06c2907190e15e8e03b538749,
  213 bytes: 212-char line + newline, inside the 1–500 gate).
- `main.py` self-validates before writing: one line, ≤ 499 chars,
  parses with `compile()`, matches its recorded sha256, and is
  executed as written via `python3 -c` in a subprocess (15 s
  timeout) whose output is checked to be a valid 8-queens board —
  8 rows of 8, exactly 8 queens, one per row, column and diagonal.
- The line from `entry.txt` run standalone with `python3 -c`
  prints the board above; queens at (0,0), (1,4), (2,7), (3,5),
  (4,2), (5,6), (6,1), (7,3).
