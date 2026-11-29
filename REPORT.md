# Parallel Simulation of Unary Arithmetic State Machines

## Project status

The implementation provides a serial unary tape simulator and an OpenMP
parallel executor for independent arithmetic jobs. Build verification,
correctness tests (CTest, `unary test`, and Python analysis unit tests), and
the full `10,000`–`250,000`-job benchmarks have been completed in a Linux Docker
container (`ubuntu:24.04`) running on the target host machine. All raw CSV
measurements, summary statistics, and SVG graphs are stored in `results/`.

## Environment

| Parameter | Recorded value |
| --- | --- |
| Host CPU | 13th Gen Intel(R) Core(TM) i5-1345U (10 physical cores, 12 logical processors) |
| Host OS | Microsoft Windows 11 Pro (10.0.26300, 64-bit) |
| Execution environment | Docker Linux container (`ubuntu:24.04`) |
| Build system | CMake 3.28.3 (`-DCMAKE_BUILD_TYPE=Release`) |
| Compiler | GNU GCC (`g++`) 13.3.0 |
| OpenMP | `-fopenmp`, specification date `201511` (OpenMP 4.5 / GCC `libgomp`) |
| Thread counts evaluated | Serial (`0` threads) and OpenMP `1`, `2`, `4`, `8` threads |
| OpenMP policies | `schedule(static)` and `schedule(dynamic, 16)` |
| Benchmark settings | `max_operand = 30`, `repeats = 10` (+ 1 warm-up), `seed = 12345` |

*(Note: Native Windows `.exe` execution was blocked on the host by Windows 11 Smart App Control enforcing code signatures on locally compiled binaries, so the verified build, CTest suite, and benchmarks ran inside Docker on the host hardware.)*

## Design

Each job owns its tape, head, control state, and result. The simulation kernel
uses sequential tape movement and marker symbols for addition, truncated
subtraction, multiplication, division, and modulo. OpenMP parallelizes only
the independent job loop. The state-machine model is documented in
[docs/state-machine.md](docs/state-machine.md).

## Correctness

The C++ test mode checks boundary operands, invalid inputs, tape symbols,
operation results, an exhaustive `0..20` operand grid, 1,000 seeded random jobs,
and serial/parallel result and transition-step agreement under static and
dynamic scheduling (`3,163` jobs total). CTest also exercises representative
`show` commands for every operation.

Commands and observed outputs:

```text
$ cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
$ cmake --build build -j
$ ctest --test-dir build --output-on-failure
Internal ctest changing into directory: /work/build
Test project /work/build
    Start 1: correctness
1/9 Test #1: correctness ......................   Passed    8.21 sec
    Start 2: show_add
2/9 Test #2: show_add .........................   Passed    0.01 sec
    Start 3: show_sub
3/9 Test #3: show_sub .........................   Passed    0.01 sec
    Start 4: show_mul
4/9 Test #4: show_mul .........................   Passed    0.03 sec
    Start 5: show_div
5/9 Test #5: show_div .........................   Passed    0.02 sec
    Start 6: show_mod
6/9 Test #6: show_mod .........................   Passed    0.01 sec
    Start 7: show_zero_add
7/9 Test #7: show_zero_add ....................   Passed    0.02 sec
    Start 8: show_truncated_subtraction
8/9 Test #8: show_truncated_subtraction .......   Passed    0.01 sec
    Start 9: show_zero_multiplication
9/9 Test #9: show_zero_multiplication .........   Passed    0.01 sec

100% tests passed, 0 tests failed out of 9

Total Test time (real) =   8.76 sec

$ ./build/unary test
PASS 3163 jobs across serial and OpenMP configurations

$ python3 -m unittest discover -s tests -v
test_multiple_workloads_and_utf8_bom (test_plot.PlotTest.test_multiple_workloads_and_utf8_bom) ... ok
test_summary_and_graphs (test_plot.PlotTest.test_summary_and_graphs) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.327s

OK
```

Across all 90 timed benchmark runs per workload, total simulated state-machine
transitions matched identically across serial and OpenMP configurations:

- `10,000` jobs: `405,660,886` steps
- `50,000` jobs: `2,165,379,479` steps
- `100,000` jobs: `4,271,137,041` steps
- `250,000` jobs: `10,737,421,044` steps

## Benchmark methodology

The benchmark uses a fixed generated dataset per workload size (`seed = 12345`,
`max_operand = 30`), one untimed warm-up run with validation, ten timed
repetitions per configuration using `omp_get_wtime()`, and identical jobs across
serial and OpenMP configurations for `10,000`, `50,000`, `100,000`, and
`250,000` jobs (`bash scripts/run_benchmarks.sh build results 30 10 12345`).
Summary statistics and SVG plots are generated from `results/raw-all.csv` by
`analysis/plot.py`.

## Results

Summary values below are computed from [results/raw-all_summary.csv](results/raw-all_summary.csv)
(generated from [results/raw-all.csv](results/raw-all.csv)):

| Jobs | Configuration | Median seconds | Variation (stddev s) | Speedup | Efficiency |
| ---: | --- | ---: | ---: | ---: | ---: |
| 10,000 | serial (`0` threads) | 0.1727 | 0.0172 | 1.00x | 100.0% |
| 10,000 | openmp `static` (`1` thread) | 0.1708 | 0.0147 | 1.01x | 101.1% |
| 10,000 | openmp `static` (`2` threads) | 0.1044 | 0.0163 | 1.65x | 82.7% |
| 10,000 | openmp `static` (`4` threads) | 0.0779 | 0.0017 | 2.22x | 55.4% |
| 10,000 | openmp `static` (`8` threads) | 0.0415 | 0.0017 | 4.16x | 52.0% |
| 10,000 | openmp `dynamic` (`1` thread) | 0.1690 | 0.0062 | 1.02x | 102.2% |
| 10,000 | openmp `dynamic` (`2` threads) | 0.0954 | 0.0119 | 1.81x | 90.5% |
| 10,000 | openmp `dynamic` (`4` threads) | 0.0745 | 0.0047 | 2.32x | 58.0% |
| 10,000 | openmp `dynamic` (`8` threads) | 0.0390 | 0.0007 | 4.42x | 55.3% |
| 50,000 | serial (`0` threads) | 0.8663 | 0.0239 | 1.00x | 100.0% |
| 50,000 | openmp `static` (`1` thread) | 0.8684 | 0.0224 | 1.00x | 99.8% |
| 50,000 | openmp `static` (`2` threads) | 0.4929 | 0.0324 | 1.76x | 87.9% |
| 50,000 | openmp `static` (`4` threads) | 0.3865 | 0.0145 | 2.24x | 56.0% |
| 50,000 | openmp `static` (`8` threads) | 0.2137 | 0.0053 | 4.05x | 50.7% |
| 50,000 | openmp `dynamic` (`1` thread) | 0.8728 | 0.0147 | 0.99x | 99.3% |
| 50,000 | openmp `dynamic` (`2` threads) | 0.5214 | 0.0481 | 1.66x | 83.1% |
| 50,000 | openmp `dynamic` (`4` threads) | 0.3769 | 0.0130 | 2.30x | 57.5% |
| 50,000 | openmp `dynamic` (`8` threads) | 0.2035 | 0.0030 | 4.26x | 53.2% |
| 100,000 | serial (`0` threads) | 1.7386 | 0.0213 | 1.00x | 100.0% |
| 100,000 | openmp `static` (`1` thread) | 1.7243 | 0.0262 | 1.01x | 100.8% |
| 100,000 | openmp `static` (`2` threads) | 1.0839 | 0.0607 | 1.60x | 80.2% |
| 100,000 | openmp `static` (`4` threads) | 0.7790 | 0.0195 | 2.23x | 55.8% |
| 100,000 | openmp `static` (`8` threads) | 0.4194 | 0.0052 | 4.15x | 51.8% |
| 100,000 | openmp `dynamic` (`1` thread) | 1.7459 | 0.0185 | 1.00x | 99.6% |
| 100,000 | openmp `dynamic` (`2` threads) | 1.1310 | 0.0625 | 1.54x | 76.9% |
| 100,000 | openmp `dynamic` (`4` threads) | 0.7625 | 0.0131 | 2.28x | 57.0% |
| 100,000 | openmp `dynamic` (`8` threads) | 0.4085 | 0.0051 | 4.26x | 53.2% |
| 250,000 | serial (`0` threads) | 4.4965 | 0.2255 | 1.00x | 100.0% |
| 250,000 | openmp `static` (`1` thread) | 4.3653 | 0.0590 | 1.03x | 103.0% |
| 250,000 | openmp `static` (`2` threads) | 2.8070 | 0.1804 | 1.60x | 80.1% |
| 250,000 | openmp `static` (`4` threads) | 1.8868 | 0.0370 | 2.38x | 59.6% |
| 250,000 | openmp `static` (`8` threads) | 1.0441 | 0.0284 | 4.31x | 53.8% |
| 250,000 | openmp `dynamic` (`1` thread) | 4.3884 | 0.0592 | 1.02x | 102.5% |
| 250,000 | openmp `dynamic` (`2` threads) | 2.8321 | 0.1305 | 1.59x | 79.4% |
| 250,000 | openmp `dynamic` (`4` threads) | 1.8814 | 0.0306 | 2.39x | 59.8% |
| 250,000 | openmp `dynamic` (`8` threads) | 1.0198 | 0.0088 | 4.41x | 55.1% |

### Generated artifacts and graphs

- Raw CSVs: [raw-10000.csv](results/raw-10000.csv), [raw-50000.csv](results/raw-50000.csv), [raw-100000.csv](results/raw-100000.csv), [raw-250000.csv](results/raw-250000.csv), [raw-all.csv](results/raw-all.csv)
- Summary CSV: [raw-all_summary.csv](results/raw-all_summary.csv)
- Graphs:
  - Execution time: [raw-all_time.svg](results/raw-all_time.svg)
  - Speedup: [raw-all_speedup.svg](results/raw-all_speedup.svg)
  - Efficiency: [raw-all_efficiency.svg](results/raw-all_efficiency.svg)

![Execution time graph](results/raw-all_time.svg)

![Speedup graph](results/raw-all_speedup.svg)

![Efficiency graph](results/raw-all_efficiency.svg)

### Scaling and scheduling interpretation

- **Consistent scaling across workload sizes:** Serial execution time grows nearly linearly with job count (`0.1727 s` for `10k`, `0.8663 s` for `50k`, `1.7386 s` for `100k`, `4.4965 s` for `250k`). Across all four workloads, `8`-thread OpenMP execution reduces median runtime to roughly `0.039–1.020 s` (`4.05x–4.42x` speedup).
- **Sub-linear speedup and hardware topology:** Efficiency is highest at `2` threads (`76.9%–90.5%`), drops to `55.4%–59.8%` at `4` threads, and settles at `50.7%–55.3%` at `8` threads. On a 13th Gen Intel Core i5-1345U (`10` physical cores / `12` logical processors, which combines `2` SMT-capable cores with `8` single-thread cores) running inside a Docker Linux container, scaling beyond 2 threads engages SMT siblings, heterogeneous cores, and per-thread `std::string` tape allocations inside `Machine`, which bounds speedup below ideal `8x`.
- **Dynamic vs. static scheduling:** At `1` and `2` threads, `static` and `dynamic` (`chunk=16`) are nearly tied because OpenMP scheduling overhead can slightly offset small imbalances. At `4` and `8` threads, `dynamic` beats `static` on every workload size (`0.0390 s` vs. `0.0415 s` at `10k`; `0.2035 s` vs. `0.2137 s` at `50k`; `0.4085 s` vs. `0.4194 s` at `100k`; `1.0198 s` vs. `1.0441 s` at `250k`) and produces substantially tighter variance (`0.0088 s` vs. `0.0284 s` stddev at `250k`, `8` threads). This matches the workload structure: unary multiplication and division require orders of magnitude more tape scans than addition or subtraction, and `dynamic, 16` redistributes unequal job lengths and thread progress rates while `static` forces faster threads to wait at the barrier.
- **1-thread overhead vs. serial:** 1-thread OpenMP stays within `±3%` of the `serial` baseline (`0.99x–1.03x`), confirming negligible OpenMP initialization overhead compared to total simulation work; values slightly above `1.00x` (`1.01x–1.03x`) fall within run-to-run variance on the serial baseline.

## Limitations and future work

Unary tapes grow linearly with operand values, and division/multiplication
perform repeated scans. This makes the workload useful for demonstrating
parallel scheduling but unsuitable as a practical arithmetic implementation.
Further work may add more formal transition-table validation, configurable
thread counts, and machine-readable experiment metadata.
