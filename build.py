#!/usr/bin/env python3
"""Copy src/ to site/. --check fails if the committed site/ differs from src/."""
import filecmp, os, shutil, sys
H = os.path.dirname(os.path.abspath(__file__)); S, O = os.path.join(H, "src"), os.path.join(H, "site")
def same(a, b):
    c = filecmp.dircmp(a, b)
    if c.left_only or c.right_only or c.diff_files or c.funny_files: return False
    return all(same(os.path.join(a, d), os.path.join(b, d)) for d in c.common_dirs)
if "--check" in sys.argv:
    ok = os.path.isdir(O) and same(S, O); print("site/ matches src/" if ok else "site/ is stale: run python3 build.py"); sys.exit(0 if ok else 1)
shutil.rmtree(O, ignore_errors=True); shutil.copytree(S, O); print("built site/")
