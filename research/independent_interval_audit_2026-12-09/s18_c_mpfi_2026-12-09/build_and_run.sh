#!/bin/sh
set -eu
g++ -O3 -march=native -std=c++17 s18_mpfi_replay.cpp -o s18_mpfi_replay -L/usr/lib/x86_64-linux-gnu -Wl,-l:libmpfi.so.0 -Wl,-l:libmpfr.so.6 -lgmp
/usr/bin/time -v ./s18_mpfi_replay
