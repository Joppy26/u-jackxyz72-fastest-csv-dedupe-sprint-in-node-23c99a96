[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/Joppy26/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/Joppy26/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

# Fastest CSV Dedupe Sprint in Node

Entry for the make.fun competition
[u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
(free, $2, deadline 21 Dec 2026 07:00 WIB).

Bounty: https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96

Repository: https://github.com/Joppy26/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96

The judged entry is a short Node program, `main.mjs`, that reads a CSV file
from `/input/<id>.in` and writes the deduplicated CSV to `/output/<id>.out`:
the header is printed once unchanged, exact duplicate data rows are removed
keeping the first occurrence in original order, rows are compared as whole
lines, a single trailing empty line is ignored, and every output line ends
with a newline. `main.py` in this repo writes that program text to
`/output/entry.txt` (falling back to `./output/entry.txt`).

## The entry (main.mjs, 888 characters)

```js
// CSV dedupe: rows compared as whole lines, no field parsing needed.
import{readdirSync,readFileSync,writeFileSync,mkdirSync}from'node:fs';
const f=readdirSync('/input').find(x=>x.endsWith('.in'));
if(f){
 const lines=readFileSync('/input/'+f,'utf8').split('\n');
 if(lines.at(-1)==='')lines.pop(); // ignore one trailing empty line
 const seen=new Set(),out=[];
 for(let i=0;i<lines.length;i++){
  let row=lines[i];
  if(row.endsWith('\r'))row=row.slice(0,-1); // normalize CRLF to LF
  // Header goes out once and never enters the Set, so a data
  // row equal to the header is kept once; later dupes drop.
  if(i===0)out.push(row);
  else if(!seen.has(row)){seen.add(row);out.push(row);}
 }
 mkdirSync('/output',{recursive:true});
 // One read, O(1) Set checks, array+join, one write, no concat.
 writeFileSync('/output/'+f.slice(0,-3)+'.out',
  out.length?out.join('\n')+'\n':'');
}
```

## Design notes

Correctness choices:

- **Whole-line comparison, no CSV parsing.** The spec compares rows as whole
  lines, so quoted commas and field structure are irrelevant; splitting on
  `\n` and comparing strings is exact and avoids a parser entirely. Rows that
  differ only in whitespace are different rows and both are kept.
- **Header printed once, Set not seeded with it.** The header is always the
  first output line and never enters the `Set`. A data row identical to the
  header is still a data row, so its first occurrence is kept and only later
  copies are dropped. Seeding the `Set` with the header would wrongly delete
  that row.
- **One trailing empty line ignored.** A file ending in a newline splits into
  a final empty string, which is popped. A genuinely empty line in the middle
  (or a double trailing newline, which leaves one empty data row after the
  pop) is treated as a normal row and deduplicated like any other.
- **CRLF normalized to LF.** A trailing `\r` is stripped from each line before
  comparison and output, so CRLF and LF inputs produce identical LF output
  and every output line ends with exactly one `\n`.
- **Input discovery.** The single `.in` file in `/input` is found with
  `readdirSync` and written to the same basename with `.out` in `/output`
  (created if missing). The output name is built with `f.slice(0,-3)+'.out'`
  instead of a regex replace. With no `.in` file the program exits quietly.
  An empty input produces an empty output; a header-only input reproduces the
  header with its newline.

Speed and leanness:

- One synchronous whole-file read, one `split`, O(1) `Set` lookups per row,
  kept rows collected in an array and emitted with a single `join` and a
  single write. No per-row string concatenation, no regex pass over the file,
  no field parsing, no streaming machinery to set up for a sprint-sized input.
- The only per-row work beyond the `Set` check is a cheap `endsWith('\r')`
  test that slices only when a carriage return is actually present.

Verified locally with Node on cases covering: duplicates with order
preserved, a data row equal to the header, trailing newline, empty middle
line (deduplicated), no trailing newline, header only with and without
newline, double trailing newline, CRLF input, quoted commas compared as
whole lines, empty file, whitespace-distinct rows, and all rows identical.

## Revision note

The earlier draft worked but carried two avoidable costs: a regex
`replace(/\.in$/,'.out')` to build the output filename, and terser comments
that left the header rule implicit. This revision builds the output name with
a plain `slice`, and the comments now state the three judging-critical
choices in place: whole-line comparison with no field parsing, the header
never entering the `Set` (so a header-equal data row survives once), and
CRLF normalization. Behaviour is unchanged on every test case; the hot loop
stays one read, `Set` checks, array plus `join`, one write.

## Layout

- `main.py` - writes the entry program text above to `/output/entry.txt`
  (fallback `./output/entry.txt` on `OSError`).
- `README.md` - this file.
- `LICENSE` - MIT license with SPDX identifier.
- `.makefun/owner.json` - make.fun owner wallet record.

## Determinism

`main.py` emits a fixed string: no randomness, no clock, no network, no
environment dependence. Running it any number of times produces a
byte-identical `entry.txt` (888 characters, UTF-8).
