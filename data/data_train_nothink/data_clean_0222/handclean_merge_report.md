# Handclean Merge Analysis Report

## Overall
- train total rows: 35440
- test total rows: 3938
- merged unique records from cleaned subsets: 8527
- handclean train rows: 7655
- handclean test rows: 872
- records with manual changes (handclean non-empty): 116
- train handclean changed rows: 95
- test handclean changed rows: 21
- train_new replaced assistant rows: 95
- test_new replaced assistant rows: 21

## Per-file Stats

| file | rows_total | rows_invalid | index_out_of_range | accepted_new | duplicate_same | conflict | user_text_mismatch |
|---|---:|---:|---:|---:|---:|---:|---:|
| test_following_conditions_are_true.json | 358 | 0 | 0 | 358 | 0 | 0 | 0 |
| test_in_response.json | 372 | 0 | 0 | 372 | 0 | 0 | 0 |
| test_then_all_of_the_following_conditions_hold_prop.json | 142 | 0 | 0 | 142 | 0 | 0 | 0 |
| train_following_conditions_are_true.json | 3166 | 0 | 0 | 3166 | 0 | 0 | 2 |
| train_in_response.json | 3218 | 0 | 0 | 3218 | 0 | 0 | 0 |
| train_then_all_of_the_following_conditions_hold_prop.json | 1271 | 0 | 0 | 1271 | 0 | 0 | 0 |

## Conflicts
- none
