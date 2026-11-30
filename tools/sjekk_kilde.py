#!/usr/bin/env python3
"""Sjekk at kanonfilene er byte-identiske med kilden oppgitt i PROVENANS.md.

Regner ut git-blob-SHA (sha1 av "blob <lengde>\\0" + innhold) for hver fil i
tabellen og sammenligner. Avslutter med kode 1 ved avvik.
"""
import hashlib
import pathlib
import re
import sys

ROT = pathlib.Path(__file__).resolve().parent.parent


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def main() -> int:
    tabell = (ROT / "PROVENANS.md").read_text(encoding="utf-8")
    rader = re.findall(r"^\| ([\w.]+\.md) \| `([0-9a-f]{40})`", tabell, re.M)
    if not rader:
        print("Fant ingen rader i PROVENANS.md")
        return 1
    feil = 0
    for fil, forventet in rader:
        faktisk = blob_sha((ROT / fil).read_bytes())
        ok = faktisk == forventet
        feil += not ok
        print(f"{'OK  ' if ok else 'AVVIK'} {fil} {faktisk[:12]}")
    print(f"{len(rader) - feil}/{len(rader)} identiske med kilden")
    return 1 if feil else 0


if __name__ == "__main__":
    sys.exit(main())
