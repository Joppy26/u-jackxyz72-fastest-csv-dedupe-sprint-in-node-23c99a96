# SPDX-License-Identifier: MIT
"""Entry generator for the make.fun "Fastest CSV Dedupe Sprint in Node"
competition (u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96).

Writes entry.txt containing the judged Node program (main.mjs): a short,
fast CSV deduplicator that reads /input/<id>.in and writes the deduplicated
CSV to /output/<id>.out. The header is printed once unchanged, exact
duplicate data rows are removed keeping the first occurrence in original
order, rows are compared as whole lines, a single trailing empty line is
ignored, and every output line ends with a newline.

The program text is fixed below; this script is deterministic and uses no
randomness, clock, or network.
"""

import os

ENTRY = r'''// CSV dedupe: rows compared as whole lines, no field parsing needed.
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
