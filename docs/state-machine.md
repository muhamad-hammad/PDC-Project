# State-machine model

Each job owns a tape and a head. The initial tape is:

```text
1...1#1...1|
```

The first run is operand `A`, `#` separates the operands, and `|` separates
the input from the output run. The simulator uses these symbols:

| Symbol | Meaning |
| --- | --- |
| `1` | Unconsumed unary value or output |
| `x` | Consumed symbol from operand A |
| `y` | Temporarily consumed symbol from operand B |
| `t` | Trial subtraction mark used by division/modulo |
| `#` | Operand separator |
| `|` | Output separator |
| `_` | Blank tape extension |

The implementation uses named control states in `Machine::state_`. The
primitive transitions are:

| State | Behavior | Next state |
| --- | --- | --- |
| `start` | Construct the tape and place the head at the first symbol | `scan_a`, `scan`, or `seek` |
| `scan_a` | Find and mark an unconsumed symbol in operand A | `append` or `halt` |
| `scan` | Find and mark an unconsumed symbol in operand B | operation-specific continuation |
| `restore` | Convert temporary marks back to `1` | operation-specific continuation |
| `seek` | Move right until a delimiter is found | caller-selected state |
| `append` | Move to the output region and append one `1` | caller-selected state |
| `count` | Count the final output run | `halt` |
| `halt` | Return the output value | terminal |

Addition consumes each input symbol and appends one output symbol. Subtraction
consumes B against A and stops when A is exhausted. Multiplication repeats a
copy of B for every A symbol. Division and modulo repeatedly attempt a full
subtraction of B from A; incomplete trials are restored, while complete trials
are committed.

The arithmetic formulas in `expected()` are validation oracles only. They are
not used by the simulation kernel.
