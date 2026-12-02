#!/bin/sh
# Re-run every Soyga check from the repo alone (no materials/ needed; all source readings are
# transcribed into the scripts and cited in NOTES.md / SOURCES.md). Output: reproduce_output.txt
cd "$(dirname "$0")" || exit 1
for s in verify_tables fvalues radiorum sphere sphere9 sphere_slips sphere_english leofric_warren; do
  echo "=================== $s.py"; python3 $s.py 2>&1
done
