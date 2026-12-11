# First-factor T1 certificate file index

Git blob identifiers below are the exact Git object IDs for the source and result files. They are Git blob IDs (SHA-1), not SHA-256 checksums.

| File | Git blob ID | UTF-8 bytes |
|---|---|---:|
| `verify_first_factor_3200_spectrum.py` | `e7fe0c2fac6b647c88a2347c23254c471075fa56` | 10361 |
| `make_compact_root_intervals.py` | `9916241b128e4f2d89f0fba4feaadaf18c500b30` | 2098 |
| `cdf_longdouble_3200.cpp` | `5b01d6ef7a8b8cd3f40edaaefb7e98e568944173` | 2060 |
| `certify_first_factor_cdf_signs.py` | `299b9346ab18b8ee81fe7c57b9a9f2157c288b55` | 4789 |
| `spectrum_interval_config.json` | `a948a0efac3157179263e4c383eb74d94fb6d10f` | 842 |
| `spectrum_intervals_3200_summary.json` | `cab4410f2247dd31aa7208e3ef7ab61835950a0e` | 2013 |
| `cdf_grid_longdouble_output.txt` | `8a04cccfe5cfcf15348f96bfb8fee0d7e655b974` | 266 |
| `cdf_sign_certificate_3200.json` | `59a7e33c28cd7dcaf6fc1e6556bbcaf6dc5b3cde` | 2099 |
| `FIRST_FACTOR_T1_INTERVAL_CERTIFICATE_2026-12-09.md` | `4cca27a921d69c45e2e7c252edc56788ed3ba93a` | 6981 |
| `ONE_CROSSING_REDUCTION_2026-12-09.md` | `db529fea6a33615294ac75c6af88d839ec178278` | 6801 |
| `cdf_coupling_bounds.json` | `ce8cb103cc7c31cd042e8c1aafe8656068203be7` | 1983 |
| `numerical_results_summary.json` | `668d59ab9a0c279e96526813a5c5474f4bda0ad5` | 2165 |
| `README.md` | `7e0424072e403167bb7bd7cabd69a5679e960cb8` | 3976 |

The root-isolation script regenerates the full 3200-mode high-precision interval table and long-double midpoint inputs. `make_compact_root_intervals.py` exports outward-expanded binary64 intervals. The generated interval tables and midpoint inputs are retained in the local reproducibility archive rather than duplicated as large generated files in this Git branch.
