# PPIT adaptation plan

## Objective

Present the unary arithmetic state-machine simulator as a small educational
programming application for PPIT. A user can launch the program, choose an
operation, enter operands, inspect the tape model, run correctness checks, and
launch a controlled benchmark.

## Implemented automatically

1. Added an interactive menu when the executable is launched without arguments.
2. Added validated menu input for operations, operands, benchmark sizes,
   repetitions, and random seeds.
3. Preserved the existing command-line modes used by CTest, CI, and benchmark
   scripts.
4. Added PPIT report structure and a reproducible PDF report generator.
5. Added PPIT submission instructions and a manual-work checklist.

## Remaining manual work

The remaining evidence depends on the target machine and group members:

- Build and run the C++/OpenMP application.
- Capture screenshots of the menu, arithmetic output, tape model, tests, and
  benchmark graphs.
- Insert the final screenshots and verified performance numbers into the report.
- Confirm names, roll numbers, group name, references, and submission ZIP.
- Practice the live demonstration and individual viva explanations.

## Submission order

1. Run the build and correctness tests.
2. Run the benchmark workflow and generate graphs.
3. Capture the required screenshots.
4. Regenerate the report PDF with the final evidence.
5. Assemble `PPIT_Project_GroupName_or_RollNumbers.zip` containing source code,
   report PDF, screenshots, and README.
6. Open the ZIP on another location and test the documented run instructions.
