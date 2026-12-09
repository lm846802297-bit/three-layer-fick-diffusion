#!/bin/sh
set -eu
mkdir -p source_xz
cat \
  source_xz/part00.bin \
  source_xz/part01_00.bin \
  source_xz/part01_01.bin \
  source_xz/part01_02.bin \
  source_xz/part01_03.bin \
  source_xz/part01_04.bin \
  source_xz/part02.bin \
  source_xz/part03_00.bin \
  source_xz/part03_01.bin \
  source_xz/part03_02.bin \
  source_xz/part03_03.bin \
  source_xz/part03_04.bin \
  source_xz/part04.bin \
  source_xz/part05.bin \
  source_xz/part06.bin \
  source_xz/part07.bin > s18_mpfi_replay_directed.cpp.xz
xz -dc s18_mpfi_replay_directed.cpp.xz > s18_mpfi_replay_directed.cpp
xz -dc native_output.txt.xz > native_output.txt
g++ -O3 -march=native -std=c++17 s18_mpfi_replay_directed.cpp -o s18_mpfi_replay_directed -L/usr/lib/x86_64-linux-gnu -Wl,-l:libmpfi.so.0 -Wl,-l:libmpfr.so.6 -lgmp
sha256sum -c SHA256SUMS
/usr/bin/time -v ./s18_mpfi_replay_directed > replay_output.txt 2> replay_time.txt
cmp native_output.txt replay_output.txt
test "$(tail -n 1 replay_output.txt)" = "S18_NUMERICAL_PASS"
sha256sum -c SHA256SUMS
