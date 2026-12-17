[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/Joppy26/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/Joppy26/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

# Fastest CSV Dedupe Sprint in Node

Bounty: https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96

Repository: https://github.com/Joppy26/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96

`main.py` deterministically writes the Node program below to
`/output/entry.txt`, falling back to `./output/entry.txt` when
`/output` is not writable. The entry is 866 characters.

## Entry

```js
// CSV dedupe sprint: keep first occurrence, preserve order, O(n) Set lookup.
// Header is not seeded into the Set, so a matching data row is kept once.
import{readFileSync,writeFileSync,readdirSync,mkdirSync}from'node:fs';
import{join}from'node:path';
const IN='/input',OUT='/output';
mkdirSync(OUT,{recursive:true});
const ids=process.argv[2]?[process.argv[2]]
 :readdirSync(IN).filter(f=>f.endsWith('.in')).map(f=>f.slice(0,-3));
for(const id of ids){
 const raw=readFileSync(join(IN,id+'.in'),'utf8').replace(/\r\n/g,'\n');
 if(!raw){writeFileSync(join(OUT,id+'.out'),'');continue}
 const lines=raw.split('\n');
 if(lines[lines.length-1]==='')lines.pop();
 const seen=new Set(),out=[lines[0]];
 for(let i=1;i<lines.length;i++){
  const row=lines[i];
  if(!seen.has(row)){seen.add(row);out.push(row)}
 }
 writeFileSync(join(OUT,id+'.out'),out.join('\n')+'\n');
}
```

## Design notes

- Reads `/input/<id>.in` and writes `/output/<id>.out`. With no
  argument it processes every `.in` file in `/input`; with an
  argument it processes only that id.
- One synchronous read, one split, one `Set` pass, one join, and
  one write per file: O(n) time in the number of rows, with no
  per-field CSV parsing, because duplicates are whole-line exact.
- The header is emitted once unchanged and is not seeded into
  the `Set`, so a data row equal to the header is kept once.
- CRLF is normalized to LF before splitting. A single trailing
  empty line from a final newline is ignored. Every output line
  ends with a newline.
- Empty input produces empty output. Header-only input produces
  the header plus a newline. Quoted commas need no special
  handling because comparison is by whole line.

## Revision note

Revision: the entry header comment was clarified to state the
keep-first, order-preserving, O(n) `Set` lookup behavior in one
line, with no change to the algorithm or output.

## Layout

- `main.py` - deterministic writer for the entry program.
- `README.md` - this file, with badges and the exact entry.
- `LICENSE` - MIT license.
- `.makefun/owner.json` - make.fun owner wallet.

## Determinism

The entry text is a fixed string in `main.py`. Running
`python3 main.py` repeatedly writes identical bytes, with LF
newlines and no timestamps, randomness, or environment input.
