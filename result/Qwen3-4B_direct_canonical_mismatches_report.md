# Qwen3-4B_direct_canonical_mismatches_report.md

Total mismatches: **65**

Tips:
- `user` 只显示截断后的单行摘要
- diff 是对 `label_norm` vs `pred_norm` 做 token 级对比

## Case 1

- user: `Transform the following sentence into Signal Temporal logic: In the event that (prop_1) or (prop_3), then the following condition holds: at a time in the future before the end of the execution (prop_2).`
- label_norm: `globally ((prop_1 or prop_3) imply finally (globally prop_2))`
- pred_norm: `globally ((prop_1 or prop_3) imply finally prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -5,4 +5,3 @@
 imply
 finally
-(globally
-prop_2))
+prop_2)
```

## Case 2

- user: `Transform the following sentence into Signal Temporal logic: Globally, while (prop_1), and (prop_3), then in response finally at a certain moment during the next 50 to 55 time units, (prop_2).`
- label_norm: `globally ((prop_1 and prop_3) imply finally [50,55] prop_2)`
- pred_norm: `globally ((prop_1 and prop_3) imply finally [50,55] (globally prop_2))`

```diff
--- label_norm
+++ pred_norm
@@ -6,3 +6,4 @@
 finally
 [50,55]
-prop_2)
+(globally
+prop_2))
```

## Case 3

- user: `Transform the following sentence into Signal Temporal logic: If (prop_3) and (prop_1) then (prop_2).`
- label_norm: `((prop_3 and prop_1) imply prop_2)`
- pred_norm: `globally ((prop_3 and prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,2 +1,3 @@
+globally
 ((prop_3
 and
```

## Case 4

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that whenever (prop_3) or the scenario that (prop_1) gets observed, then all of the following conditions hold: (prop_2).`
- label_norm: `globally ((prop_3 or prop_1) imply finally prop_2)`
- pred_norm: `globally ((prop_3 or prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-finally
 prop_2)
```

## Case 5

- user: `Transform the following sentence into Signal Temporal logic: Whenever (prop_1) happens, then (prop_2) and (prop_3) will always be the case.`
- label_norm: `globally (prop_1 imply (prop_2 and prop_3))`
- pred_norm: `globally (prop_1 imply (globally prop_2 and prop_3))`

```diff
--- label_norm
+++ pred_norm
@@ -2,5 +2,6 @@
 (prop_1
 imply
-(prop_2
+(globally
+prop_2
 and
 prop_3))
```

## Case 6

- user: `Transform the following sentence into Signal Temporal logic: If (prop_2) and (prop_3) then (prop_1).`
- label_norm: `((prop_2 and prop_3) imply prop_1)`
- pred_norm: `globally ((prop_2 and prop_3) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -1,2 +1,3 @@
+globally
 ((prop_2
 and
```

## Case 7

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that in case that (prop_1) and (prop_3), then in response (prop_2).`
- label_norm: `globally ((prop_1 and prop_3) imply globally prop_2)`
- pred_norm: `globally ((prop_1 and prop_3) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-globally
 prop_2)
```

## Case 8

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that in case that (prop_3) or the scenario that (prop_2) is observed, then the following condition holds: for each time instant within the coming 8396 to 11540 time units at a certain time instant starting between 39 to 39 time units the event that (prop_1) should be detected.`
- label_norm: `globally ((prop_3 or prop_2) imply globally [8396,11540] (finally [8396,11540] prop_1))`
- pred_norm: `globally ((prop_3 or prop_2) imply globally [8396,11540] (finally [39,39] prop_1))`

```diff
--- label_norm
+++ pred_norm
@@ -7,4 +7,4 @@
 [8396,11540]
 (finally
-[8396,11540]
+[39,39]
 prop_1))
```

## Case 9

- user: `Transform the following sentence into Signal Temporal logic: In the case (prop_3), and (prop_2), then (prop_1).`
- label_norm: `globally ((prop_3 and prop_2) imply globally prop_1)`
- pred_norm: `globally ((prop_3 and prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-globally
 prop_1)
```

## Case 10

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that in case that (prop_1), or (prop_2) then all of the following conditions are true: (prop_3).`
- label_norm: `globally ((prop_1 or prop_2) imply globally prop_3)`
- pred_norm: `globally ((prop_1 or prop_2) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-globally
 prop_3)
```

## Case 11

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that in case that (prop_2) and (prop_1), then all of the following conditions hold: (prop_3).`
- label_norm: `globally ((prop_2 and prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 and prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 12

- user: `Transform the following sentence into Signal Temporal logic: While (prop_2) and (prop_3) are happening, the scenario (prop_1) should be observed within the next 16 to 64 time units.`
- label_norm: `globally ((prop_2 and prop_3) imply finally [16,64] prop_1)`
- pred_norm: `globally ((prop_2 and prop_3) imply globally [53,57] (finally [16,64] prop_1))`

```diff
--- label_norm
+++ pred_norm
@@ -4,5 +4,7 @@
 prop_3)
 imply
-finally
+globally
+[53,57]
+(finally
 [16,64]
-prop_1)
+prop_1))
```

## Case 13

- user: `Transform the following sentence into Signal Temporal logic: Globally, everytime when (prop_3), and the transition action that (prop_1) occurs then all of the following conditions hold: (prop_2).`
- label_norm: `globally ((prop_3 and prop_1) imply globally prop_2)`
- pred_norm: `globally ((prop_3 and prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_2)
```

## Case 14

- user: `Transform the following sentence into Signal Temporal logic: If the event (prop_1) happens, then (prop_3) will happen and (prop_2) will happen without any delay.`
- label_norm: `globally ((prop_1 and prop_3) imply prop_2)`
- pred_norm: `globally (prop_1 imply (prop_3 and prop_2))`

```diff
--- label_norm
+++ pred_norm
@@ -1,6 +1,6 @@
 globally
-((prop_1
+(prop_1
+imply
+(prop_3
 and
-prop_3)
-imply
-prop_2)
+prop_2))
```

## Case 15

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that everytime when the scenario that (prop_3) is observed or (prop_2), then all of the following conditions are true: (prop_1).`
- label_norm: `globally ((prop_3 or prop_2) imply globally prop_1)`
- pred_norm: `globally ((prop_3 or prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-globally
 prop_1)
```

## Case 16

- user: `Transform the following sentence into Signal Temporal logic: Globally, everytime when (prop_3) and (prop_2) then all of the following conditions hold: (prop_1).`
- label_norm: `globally ((prop_3 and prop_2) imply globally prop_1)`
- pred_norm: `globally ((prop_3 and prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-globally
 prop_1)
```

## Case 17

- user: `Transform the following sentence into Signal Temporal logic: In case that (prop_2), and (prop_1), then all of the following conditions are true: (prop_3).`
- label_norm: `globally ((prop_2 and prop_1) imply finally prop_3)`
- pred_norm: `globally ((prop_2 and prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-finally
 prop_3)
```

## Case 18

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that whenever (prop_1) then all of the following conditions hold: (prop_2).`
- label_norm: `globally (prop_1 imply globally prop_2)`
- pred_norm: `globally (prop_1 imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -2,4 +2,3 @@
 (prop_1
 imply
-globally
 prop_2)
```

## Case 19

- user: `Transform the following sentence into Signal Temporal logic: do not (prop_1) and when possible (prop_2)`
- label_norm: `negation (finally prop_1 and finally prop_2)`
- pred_norm: `negation (prop_1 and finally prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,5 +1,4 @@
 negation
-(finally
-prop_1
+(prop_1
 and
 finally
```

## Case 20

- user: `Transform the following sentence into Signal Temporal logic: Everytime when (prop_2) and the event that (prop_1) happens then all of the following conditions hold: (prop_3).`
- label_norm: `globally ((prop_2 and prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 and prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 21

- user: `Transform the following sentence into Signal Temporal logic: Whenever (prop_1), and the event that (prop_2) is observed then (prop_3).`
- label_norm: `globally ((prop_1 and prop_2) imply globally prop_3)`
- pred_norm: `globally ((prop_1 and prop_2) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-globally
 prop_3)
```

## Case 22

- user: `Transform the following sentence into Signal Temporal logic: In the event that (prop_3) or (prop_1), then the following condition holds: at a time in the future before the end of the execution (prop_2).`
- label_norm: `globally ((prop_3 or prop_1) imply finally (globally prop_2))`
- pred_norm: `globally ((prop_3 or prop_1) imply finally prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -5,4 +5,3 @@
 imply
 finally
-(globally
-prop_2))
+prop_2)
```

## Case 23

- user: `Transform the following sentence into Signal Temporal logic: Everytime when (prop_2), and the event that (prop_3) gets detected then all of the following conditions hold: (prop_1).`
- label_norm: `globally ((prop_2 and prop_3) imply globally prop_1)`
- pred_norm: `globally ((prop_2 and prop_3) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-globally
 prop_1)
```

## Case 24

- user: `Transform the following sentence into Signal Temporal logic: In the case (prop_2) and (prop_1) then (prop_3).`
- label_norm: `globally ((prop_2 and prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 and prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 25

- user: `Transform the following sentence into Signal Temporal logic: Globally, in case that (prop_2), and (prop_3), then in response (prop_1).`
- label_norm: `globally ((prop_2 and prop_3) imply globally prop_1)`
- pred_norm: `globally ((prop_2 and prop_3) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-globally
 prop_1)
```

## Case 26

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that when (prop_3), and (prop_1), then the following condition is true: (prop_2).`
- label_norm: `globally ((prop_3 and prop_1) imply globally prop_2)`
- pred_norm: `globally ((prop_3 and prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_2)
```

## Case 27

- user: `Transform the following sentence into Signal Temporal logic: Globally, everytime when (prop_3), and (prop_2) then in response (prop_1).`
- label_norm: `globally ((prop_3 and prop_2) imply globally prop_1)`
- pred_norm: `globally ((prop_3 and prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-globally
 prop_1)
```

## Case 28

- user: `Transform the following sentence into Signal Temporal logic: In the case (prop_1), or (prop_2) then in response (prop_3).`
- label_norm: `globally ((prop_1 or prop_2) imply globally prop_3)`
- pred_norm: `globally ((prop_1 or prop_2) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-globally
 prop_3)
```

## Case 29

- user: `Transform the following sentence into Signal Temporal logic: Once (prop_2), (prop_3) and (prop_1).`
- label_norm: `(finally prop_2 imply (prop_3 and prop_1))`
- pred_norm: `(prop_2 imply (prop_3 and prop_1))`

```diff
--- label_norm
+++ pred_norm
@@ -1,4 +1,3 @@
-(finally
-prop_2
+(prop_2
 imply
 (prop_3
```

## Case 30

- user: `Transform the following sentence into Signal Temporal logic: If (prop_2) then (prop_3) and (prop_1) will happen at the same time.`
- label_norm: `globally (prop_2 imply (prop_3 or prop_1))`
- pred_norm: `globally (prop_2 imply (prop_3 and prop_1))`

```diff
--- label_norm
+++ pred_norm
@@ -3,4 +3,4 @@
 imply
 (prop_3
-or
+and
 prop_1))
```

## Case 31

- user: `Transform the following sentence into Signal Temporal logic: Whenever the scenario that (prop_3) gets detected, and the scenario that (prop_1) happens, then the following condition holds: for every moment within the coming 8676 time units the event that (prop_2) shall happen finally at a certain time instant within the next 356 to 1966 time units.`
- label_norm: `globally ((prop_3 and prop_1) imply globally [8676,8676] (finally [356,1966] prop_2))`
- pred_norm: `globally ((prop_3 and prop_1) imply globally [356,8676] (finally [0,1966] prop_2))`

```diff
--- label_norm
+++ pred_norm
@@ -5,6 +5,6 @@
 imply
 globally
-[8676,8676]
+[356,8676]
 (finally
-[356,1966]
+[0,1966]
 prop_2))
```

## Case 32

- user: `Transform the following sentence into Signal Temporal logic: don't (prop_1) or (prop_2)`
- label_norm: `negation (finally prop_1 or prop_2)`
- pred_norm: `negation (prop_1 or prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,5 +1,4 @@
 negation
-(finally
-prop_1
+(prop_1
 or
 prop_2)
```

## Case 33

- user: `Transform the following sentence into Signal Temporal logic: Globally, if (prop_2) and (prop_1) then in response (prop_3).`
- label_norm: `globally ((prop_2 and prop_1) imply finally prop_3)`
- pred_norm: `globally ((prop_2 and prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-finally
 prop_3)
```

## Case 34

- user: `Transform the following sentence into Signal Temporal logic: In the case (prop_2) or (prop_3) then all of the following conditions hold: (prop_1).`
- label_norm: `globally ((prop_2 or prop_3) imply globally prop_1)`
- pred_norm: `globally ((prop_2 or prop_3) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-globally
 prop_1)
```

## Case 35

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that when (prop_2), or (prop_3) then the following condition is true: there will be sometime in the future before the execution ends, at which (prop_1).`
- label_norm: `globally ((prop_2 or prop_3) imply finally (globally prop_1))`
- pred_norm: `globally ((prop_2 or prop_3) imply finally prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -5,4 +5,3 @@
 imply
 finally
-(globally
-prop_1))
+prop_1)
```

## Case 36

- user: `Transform the following sentence into Signal Temporal logic: Globally, if (prop_2), and (prop_1) then the following condition is true: continuously (prop_3).`
- label_norm: `globally ((prop_2 and prop_1) imply prop_3)`
- pred_norm: `globally ((prop_2 and prop_1) imply globally prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,3 +4,4 @@
 prop_1)
 imply
+globally
 prop_3)
```

## Case 37

- user: `Transform the following sentence into Signal Temporal logic: Globally, when (prop_3) or (prop_1) then all of the following conditions hold: (prop_2).`
- label_norm: `globally ((prop_3 or prop_1) imply finally prop_2)`
- pred_norm: `globally ((prop_3 or prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-finally
 prop_2)
```

## Case 38

- user: `Transform the following sentence into Signal Temporal logic: If (prop_3), or (prop_2), then the following condition is true: (prop_1).`
- label_norm: `globally ((prop_3 or prop_2) imply globally prop_1)`
- pred_norm: `globally ((prop_3 or prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-globally
 prop_1)
```

## Case 39

- user: `Transform the following sentence into Signal Temporal logic: Everytime when (prop_2), and the event that (prop_1) gets detected then all of the following conditions hold: (prop_3).`
- label_norm: `globally ((prop_2 and prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 and prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 40

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that in case that (prop_2), or (prop_3), then the following condition holds: there shall be a time within the first 58 to 74 time units finally, at which (prop_1).`
- label_norm: `globally ((prop_2 or prop_3) imply finally [58,74] (globally prop_1))`
- pred_norm: `globally ((prop_2 or prop_3) imply finally [58,74] prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -6,4 +6,3 @@
 finally
 [58,74]
-(globally
-prop_1))
+prop_1)
```

## Case 41

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that if (prop_1), and the event that (prop_2) is observed then in response consecutively (prop_3).`
- label_norm: `globally ((prop_1 and prop_2) imply prop_3)`
- pred_norm: `globally ((prop_1 and prop_2) imply globally prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,3 +4,4 @@
 prop_2)
 imply
+globally
 prop_3)
```

## Case 42

- user: `Transform the following sentence into Signal Temporal logic: Globally, in case that (prop_1), and the scenario that (prop_2) gets detected, then the following condition holds: there shall exist a certain moment in the future eventually, at which (prop_3).`
- label_norm: `globally ((prop_1 and prop_2) imply finally (globally prop_3))`
- pred_norm: `globally ((prop_1 and prop_2) imply finally prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -5,4 +5,3 @@
 imply
 finally
-(globally
-prop_3))
+prop_3)
```

## Case 43

- user: `Transform the following sentence into Signal Temporal logic: at some time (prop_1) and don't (prop_2)`
- label_norm: `finally (prop_1 and negation (finally prop_2))`
- pred_norm: `finally (prop_1 and negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -3,4 +3,3 @@
 and
 negation
-(finally
-prop_2))
+prop_2)
```

## Case 44

- user: `Transform the following sentence into Signal Temporal logic: When (prop_1), and (prop_3) then the following condition is true: (prop_2).`
- label_norm: `globally ((prop_1 and prop_3) imply finally prop_2)`
- pred_norm: `globally ((prop_1 and prop_3) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-finally
 prop_2)
```

## Case 45

- user: `Transform the following sentence into Signal Temporal logic: don't (prop_1) or when possible (prop_2)`
- label_norm: `negation (finally prop_1 or finally prop_2)`
- pred_norm: `negation (prop_1 or finally prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,5 +1,4 @@
 negation
-(finally
-prop_1
+(prop_1
 or
 finally
```

## Case 46

- user: `Transform the following sentence into Signal Temporal logic: As soon as (prop_2) and (prop_1) then in response (prop_3).`
- label_norm: `globally ((prop_2 and prop_1) imply finally prop_3)`
- pred_norm: `globally ((prop_2 and prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-finally
 prop_3)
```

## Case 47

- user: `Transform the following sentence into Signal Temporal logic: For each time instant in the future if (prop_3) and (prop_1), then (prop_2).`
- label_norm: `(globally (prop_3 and prop_1) imply prop_2)`
- pred_norm: `globally ((prop_3 and prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,4 +1,4 @@
-(globally
-(prop_3
+globally
+((prop_3
 and
 prop_1)
```

## Case 48

- user: `Transform the following sentence into Signal Temporal logic: On condition that the event that (prop_1) happens and the scenario that (prop_2) occurs, then in response for each time point in the first 8017 to 8066 time units, the event that (prop_3) has to get detected at a certain time point after between 65 to 65 time units.`
- label_norm: `globally ((prop_1 and prop_2) imply globally [8017,8066] (finally [8017,8066] prop_3))`
- pred_norm: `globally ((prop_1 and prop_2) imply globally [8017,8066] (finally [65,65] prop_3))`

```diff
--- label_norm
+++ pred_norm
@@ -7,4 +7,4 @@
 [8017,8066]
 (finally
-[8017,8066]
+[65,65]
 prop_3))
```

## Case 49

- user: `Transform the following sentence into Signal Temporal logic: Whenever (prop_2) happens, then (prop_1) and (prop_3) will always be the case.`
- label_norm: `globally (prop_2 imply (prop_1 and prop_3))`
- pred_norm: `globally (prop_2 imply (globally prop_1 and prop_3))`

```diff
--- label_norm
+++ pred_norm
@@ -2,5 +2,6 @@
 (prop_2
 imply
-(prop_1
+(globally
+prop_1
 and
 prop_3))
```

## Case 50

- user: `Transform the following sentence into Signal Temporal logic: Globally, while (prop_3), and (prop_2), (prop_1).`
- label_norm: `globally ((prop_3 and prop_2) imply finally (globally prop_1))`
- pred_norm: `globally ((prop_3 and prop_2) imply globally (finally prop_1))`

```diff
--- label_norm
+++ pred_norm
@@ -4,5 +4,5 @@
 prop_2)
 imply
-finally
-(globally
+globally
+(finally
 prop_1))
```

## Case 51

- user: `Transform the following sentence into Signal Temporal logic: If (prop_2) is equivalent to (prop_4) or if (prop_3) then (prop_1).`
- label_norm: `(((prop_2 equal prop_4) or prop_3) imply prop_1)`
- pred_norm: `((prop_2 equal prop_4) or (prop_3 imply prop_1))`

```diff
--- label_norm
+++ pred_norm
@@ -1,7 +1,7 @@
-(((prop_2
+((prop_2
 equal
 prop_4)
 or
-prop_3)
+(prop_3
 imply
-prop_1)
+prop_1))
```

## Case 52

- user: `Transform the following sentence into Signal Temporal logic: don't (prop_1) and (prop_2)`
- label_norm: `negation (finally prop_1 and prop_2)`
- pred_norm: `negation (prop_1 and prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,5 +1,4 @@
 negation
-(finally
-prop_1
+(prop_1
 and
 prop_2)
```

## Case 53

- user: `Transform the following sentence into Signal Temporal logic: don't (prop_1) can infer that (prop_2)`
- label_norm: `(negation prop_1 imply prop_2)`
- pred_norm: `(negation (finally prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,4 +1,5 @@
 (negation
-prop_1
+(finally
+prop_1)
 imply
 prop_2)
```

## Case 54

- user: `Transform the following sentence into Signal Temporal logic: While (prop_3) and (prop_1) are happening, the scenario (prop_2) should be observed within the next 16 to 64 time units.`
- label_norm: `globally ((prop_3 and prop_1) imply finally [16,64] prop_2)`
- pred_norm: `globally ((prop_3 and prop_1) imply globally [53,57] (finally [16,64] prop_2))`

```diff
--- label_norm
+++ pred_norm
@@ -4,5 +4,7 @@
 prop_1)
 imply
-finally
+globally
+[53,57]
+(finally
 [16,64]
-prop_2)
+prop_2))
```

## Case 55

- user: `Transform the following sentence into Signal Temporal logic: Everytime when (prop_3) and then consecutively this condition will be lasting for each moment during the subsequent 74 time units then in response (prop_1), (prop_2).`
- label_norm: `globally (globally prop_3 imply (prop_1 until prop_2))`
- pred_norm: `globally (globally prop_3 imply (prop_1 and prop_2))`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,4 @@
 imply
 (prop_1
-until
+and
 prop_2))
```

## Case 56

- user: `Transform the following sentence into Signal Temporal logic: If (prop_1) then (prop_2) and (prop_3) will happen at the same time.`
- label_norm: `globally (prop_1 imply (prop_2 or prop_3))`
- pred_norm: `globally (prop_1 imply (prop_2 and prop_3))`

```diff
--- label_norm
+++ pred_norm
@@ -3,4 +3,4 @@
 imply
 (prop_2
-or
+and
 prop_3))
```

## Case 57

- user: `Transform the following sentence into Signal Temporal logic: In case that the scenario that (prop_2) occurs, or (prop_1) then all of the following conditions hold: (prop_3).`
- label_norm: `globally ((prop_2 or prop_1) imply finally prop_3)`
- pred_norm: `globally ((prop_2 or prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-finally
 prop_3)
```

## Case 58

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that when (prop_3), or (prop_2) then the following condition is true: there will be sometime in the future before the execution ends, at which (prop_1).`
- label_norm: `globally ((prop_3 or prop_2) imply finally (globally prop_1))`
- pred_norm: `globally ((prop_3 or prop_2) imply finally prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -5,4 +5,3 @@
 imply
 finally
-(globally
-prop_1))
+prop_1)
```

## Case 59

- user: `Transform the following sentence into Signal Temporal logic: If (prop_1) happens, then (prop_2) and (prop_3) will happen at the same time.`
- label_norm: `globally (prop_1 imply (prop_2 or prop_3))`
- pred_norm: `globally (prop_1 imply (prop_2 and prop_3))`

```diff
--- label_norm
+++ pred_norm
@@ -3,4 +3,4 @@
 imply
 (prop_2
-or
+and
 prop_3))
```

## Case 60

- user: `Transform the following sentence into Signal Temporal logic: Globally, during the interval that (prop_1), and (prop_3), then (prop_2).`
- label_norm: `globally ((prop_1 and prop_3) imply globally prop_2)`
- pred_norm: `globally ((prop_1 and prop_3) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-globally
 prop_2)
```

## Case 61

- user: `Transform the following sentence into Signal Temporal logic: On condition that the event that (prop_3) happens and the scenario that (prop_2) occurs, then in response for each time point in the first 3234 to 4305 time units, the event that (prop_1) has to get detected at a certain time point after between 65 to 65 time units.`
- label_norm: `globally ((prop_3 and prop_2) imply globally [3234,4305] (finally [3234,4305] prop_1))`
- pred_norm: `globally ((prop_3 and prop_2) imply globally [3234,4305] (finally [65,65] prop_1))`

```diff
--- label_norm
+++ pred_norm
@@ -7,4 +7,4 @@
 [3234,4305]
 (finally
-[3234,4305]
+[65,65]
 prop_1))
```

## Case 62

- user: `Transform the following sentence into Signal Temporal logic: Until (prop_1) happens between 214 and 258 time units, keep (prop_3) happening and ensure that (prop_2) does not happen.`
- label_norm: `((prop_3 until [214,258] prop_1) and negation prop_2)`
- pred_norm: `((prop_1 and prop_3) until [214,258] negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,7 +1,7 @@
-((prop_3
+((prop_1
+and
+prop_3)
 until
 [214,258]
-prop_1)
-and
 negation
 prop_2)
```

## Case 63

- user: `Transform the following sentence into Signal Temporal logic: Until (prop_2) is equivalent to (prop_3) and this scenario is held within 284 to 460 time units, make sure that (prop_1) does not happen.`
- label_norm: `((prop_2 equal prop_3) until [284,460] negation prop_1)`
- pred_norm: `(negation prop_2 until [284,460] (prop_3 equal prop_1))`

```diff
--- label_norm
+++ pred_norm
@@ -1,7 +1,7 @@
-((prop_2
-equal
-prop_3)
+(negation
+prop_2
 until
 [284,460]
-negation
-prop_1)
+(prop_3
+equal
+prop_1))
```

## Case 64

- user: `Transform the following sentence into Signal Temporal logic: For each time instant in the next 169 to 371 time units, ensure that (prop_3) is true, and in this situation (prop_1) and (prop_2) are equivalent.`
- label_norm: `(globally [169,371] prop_3 and (prop_2 equal prop_1))`
- pred_norm: `(globally [169,371] prop_3 imply (prop_1 equal prop_2))`

```diff
--- label_norm
+++ pred_norm
@@ -2,6 +2,6 @@
 [169,371]
 prop_3
-and
-(prop_2
+imply
+(prop_1
 equal
-prop_1))
+prop_2))
```

## Case 65

- user: `Transform the following sentence into Signal Temporal logic: Until at some point between 80 to 140 time units, the negation of (prop_1) happens, if (prop_3) happens, then (prop_2) should also happen.`
- label_norm: `((prop_3 imply prop_2) until [80,140] negation prop_1)`
- pred_norm: `((prop_1 imply prop_3) until [80,140] negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,7 +1,7 @@
-((prop_3
+((prop_1
 imply
-prop_2)
+prop_3)
 until
 [80,140]
 negation
-prop_1)
+prop_2)
```

