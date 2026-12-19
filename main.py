#!/usr/bin/env python3
"""The dog did it.

A chubby orange cat sits squarely on a computer keyboard, one paw
planted on a giant red ENTER key, halo glowing, pointing accusingly
at the family dog asleep in its bed while the monitor behind glows
with the gibberish "asdfghjkl" and a torn-paper banner reading
"THE DOG DID IT". The 1024x1024 picture ships beside this file as
base64 text (picture.b64) and is written deterministically to
/output/entry.png, stdlib only. Scene breakdown in SCENE.md.
"""
import base64
import os


def picture_bytes():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "picture.b64"), "r", encoding="ascii") as f:
        return base64.b64decode(f.read().strip())


def main():
    picture = picture_bytes()
    if not picture.startswith(b"\xff\xd8\xff"):
        raise ValueError("picture.b64 does not hold a JPEG picture")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(picture)


if __name__ == "__main__":
    main()
