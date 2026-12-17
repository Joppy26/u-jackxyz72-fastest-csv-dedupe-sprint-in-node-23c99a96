# SPDX-License-Identifier: MIT
"""Entry generator for the make.fun "Fastest CSV Dedupe Sprint in Node"
competition.

Writes entry.txt containing the judged Node program (main.mjs): a short,
fast CSV deduplicator that reads /input/<id>.in and writes the deduplicated
CSV to /output/<id>.out. The program text is fixed below; this script is
deterministic and uses no randomness, clock, or network.
"""

import os

ENTRY = r'''// CSV dedupe: whole-line compare, so no field parsing.
import{readdirSync,readFileSync,writeFileSync,mkdirSync}from'node:fs';
const f=readdirSync('/input').find(x=>x.endsWith('.in'));
if(f){
 const lines=readFileSync('/input/'+f,'utf8').split('\n');
 if(lines.at(-1)==='')lines.pop(); // drop one trailing empty line
 const seen=new Set(),out=[];
 for(let i=0;i<lines.length;i++){
  let row=lines[i];
  if(row.endsWith('\r'))row=row.slice(0,-1); // CRLF -> LF
  // Header once, Set unseeded: a data row equal to it
  // is kept once as data; later exact dupes drop.
  if(i===0)out.push(row);
  else if(!seen.has(row)){seen.add(row);out.push(row);}
 }
 mkdirSync('/output',{recursive:true});
 // One read, Set lookups, array+join, one write.
 writeFileSync('/output/'+f.replace(/\.in$/,'.out'),
  out.length?out.join('\n')+'\n':'');
}
'''


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
