# SPDX-License-Identifier: MIT
"""Emit the Node entry program for the CSV dedupe sprint.

The generated program keeps the header, drops exact duplicate data
rows after their first appearance, and preserves the original order.
This writer is deterministic: it always writes the same bytes.
"""

from pathlib import Path

ENTRY = r"""// CSV dedupe sprint: keep first occurrence, preserve order, O(n) Set lookup.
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
"""


def main() -> None:
    """Write ENTRY to /output/entry.txt, falling back locally."""
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8", newline="\n")
    except OSError:
        target = Path("./output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
