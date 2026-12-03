# g1 results draft (main tier)

Crossover: **UNRESOLVED**

| Gate | Estimate (points) | 95% item interval | Per seed | Verdict |
|---|---|---|---|---|
| A1_easy_not_subsumed | -1.29 | [-4.25, 1.59] | -1.29 | **UNRESOLVED** |
| A2_hard_end_needs_hard_data | 2.29 | [-2.29, 6.87] | 2.29 | **UNRESOLVED** |
| A3a_more_hard_training_forgets | -0.76 | [-3.41, 1.82] | -0.76 | **UNRESOLVED** |
| A3b_repeated_hard_slice_forgets | 10.61 | [7.66, 13.50] | 10.61 | **SUPPORTED** |

| Arm | GSM8K % | MATH-500 L4-5 % | MATH-500 all % | bpb L1 | bpb L3 | bpb web |
|---|---|---|---|---|---|---|
| base | 28.7 | 8.4 | | | | |
| E | 43.1 | 9.5 | 24.0 | 0.129 | 0.390 | 0.818 |
| H | 44.4 | 11.8 | 25.4 | 0.222 | 0.342 | 0.816 |
| M | 44.7 | 11.8 | 24.6 | 0.132 | 0.346 | 0.814 |
| N | 24.0 | 6.1 | 14.8 | 0.225 | 0.383 | 0.799 |
| Hrep | 33.8 | 8.0 | 16.8 | 0.394 | 0.539 | 0.854 |
