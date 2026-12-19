"""Vis én tekst fra eget, lokalt tekstarkiv uten å skrive til disk."""
import argparse
from pathlib import Path
import struct
import subprocess

def u(b,i):
    return struct.unpack_from('<I',b,i)[0]

def members(b):
    assert b[:4]==b'SARC'
    base=u(b,12)
    n=struct.unpack_from('<H',b,26)[0]
    for i in range(32,32+16*n,16):
        p=40+16*n+4*(u(b,i+4)&0xffffff)
        yield b[p:b.index(0,p)].decode(),b[base+u(b,i+8):base+u(b,i+12)]

def sections(b):
    assert b[:8]==b'MsgStdBn'
    p=32
    while p<len(b):
        end=p+16+u(b,p+4)
        yield b[p:p+4].decode(),p,b[p+16:end]
        p=(end+15)&~15

def entries(b):
    (_,_,labels),(_,_,txt)=sections(b)
    names=[None]*u(txt,0)
    for j in range(u(labels,0)):
        count,p=struct.unpack_from('<II',labels,4+8*j)
        for _ in range(count):
            size=labels[p]
            name=labels[p+1:p+1+size].decode()
            p+=1+size
            index=u(labels,p)
            assert names[index] is None
            names[index]=name
            p+=4
    offsets=[u(txt,4+4*i) for i in range(len(names))]+[len(txt)]
    for i,name in enumerate(names):
        raw=txt[offsets[i]:offsets[i+1]]
        assert raw.endswith(b'\0') and name
        yield name,raw[:-1]

def split(raw):
    tags=[]
    start=p=0
    parts=[]
    while p<len(raw):
        if raw[p] in (14,15):
            parts.append(raw[start:p].decode())
            start=p+(7+int.from_bytes(raw[p+5:p+7],'little') if raw[p]==14 else 5)
            assert start<=len(raw)
            tags.append(raw[p:start])
            parts.append('{'+str(len(tags))+'}')
            p=start
        else:
            p+=1
    parts.append(raw[start:].decode())
    return ''.join(parts),tags


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arkiv", type=Path)
    parser.add_argument("fil", help="Relativ filbane fra nb-NO")
    parser.add_argument("id")
    args = parser.parse_args()
    data = subprocess.check_output(["zstd", "-dc", "--", str(args.arkiv)])
    for name, blob in members(data):
        if name + ".json" != args.fil:
            continue
        for key, raw in entries(blob):
            if key == args.id:
                print(split(raw)[0].rstrip("\0"))
                return
    parser.error("Fant ikke filen eller tekst-ID-en i arkivet.")


if __name__ == "__main__":
    main()
