# Qwen3-1.7B_direct_canonical_mismatches_train_report.md

Total mismatches: **335**

Tips:
- `user` 只显示截断后的单行摘要
- diff 是对 `label_norm` vs `pred_norm` 做 token 级对比

## Case 1

- user: `Transform the following sentence into Signal Temporal logic: If either the event (prop_2) or the transition action (prop_1) is detected, then all of the following conditions will be met: (prop_3).`
- label_norm: `globally ((prop_2 or prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 or prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 2

- user: `Transform the following sentence into Signal Temporal logic: While (prop_1) and (prop_2), then (prop_3).`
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

## Case 3

- user: `Transform the following sentence into Signal Temporal logic: As soon as (prop_3), and (prop_2) then the following condition is true: (prop_1).`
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

## Case 4

- user: `Transform the following sentence into Signal Temporal logic: Globally, if (prop_1), or (prop_2) then the following condition is true: (prop_3).`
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

## Case 5

- user: `Transform the following sentence into Signal Temporal logic: Globally, whenever the scenario that (prop_3) does not take place and (prop_1), then the following condition is true: (prop_2).`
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

## Case 6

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

## Case 7

- user: `Transform the following sentence into Signal Temporal logic: Everytime when (prop_1) and the event that (prop_3) takes place then the following condition is true: (prop_2).`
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

- user: `Transform the following sentence into Signal Temporal logic: As soon as (prop_3) and (prop_1) then in response (prop_2).`
- label_norm: `globally ((prop_3 and prop_1) imply finally prop_2)`
- pred_norm: `globally ((prop_3 and prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-finally
 prop_2)
```

## Case 9

- user: `Transform the following sentence into Signal Temporal logic: (prop_2). (prop_1) once.`
- label_norm: `(prop_2 and prop_1)`
- pred_norm: `prop_2 and (finally prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -1,3 +1,4 @@
-(prop_2
+prop_2
 and
+(finally
 prop_1)
```

## Case 10

- user: `Transform the following sentence into Signal Temporal logic: Globally, everytime when (prop_2), and (prop_1) then in response (prop_3).`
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

## Case 11

- user: `Transform the following sentence into Signal Temporal logic: Globally, if (prop_3) and (prop_2), then all of the following conditions hold: (prop_1).`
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

## Case 12

- user: `Transform the following sentence into Signal Temporal logic: Everytime when (prop_3), or (prop_2), then (prop_1).`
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

## Case 13

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that everytime when (prop_2), and (prop_3) then the following condition is true: (prop_1).`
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

## Case 14

- user: `Transform the following sentence into Signal Temporal logic: It is not the case that if (prop_2) then (prop_1) happens and this scenario will hold until (prop_3).`
- label_norm: `(negation (prop_2 imply prop_1) until prop_3)`
- pred_norm: `negation ((prop_2 imply prop_1) until prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -1,4 +1,4 @@
-(negation
-(prop_2
+negation
+((prop_2
 imply
 prop_1)
```

## Case 15

- user: `Transform the following sentence into Signal Temporal logic: If (prop_5) happens, then keep (prop_7) to be true until (prop_6) in the next 300 time units, otherwise, if (prop_1) then (prop_2) and if (prop_4) then (prop_3).`
- label_norm: `((prop_5 imply (prop_7 until [0,300] prop_6)) or ((prop_1 imply prop_2) and (prop_4 imply prop_3)))`
- pred_norm: `(((prop_5 imply prop_7) until [0,300] prop_6) or ((prop_1 imply prop_2) and (prop_4 imply prop_3)))`

```diff
--- label_norm
+++ pred_norm
@@ -1,8 +1,8 @@
-((prop_5
+(((prop_5
 imply
-(prop_7
+prop_7)
 until
 [0,300]
-prop_6))
+prop_6)
 or
 ((prop_1
```

## Case 16

- user: `Transform the following sentence into Signal Temporal logic: (prop_1) or don't (prop_2)`
- label_norm: `(prop_1 or negation (finally prop_2))`
- pred_norm: `(prop_1 or negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -2,4 +2,3 @@
 or
 negation
-(finally
-prop_2))
+prop_2)
```

## Case 17

- user: `Transform the following sentence into Signal Temporal logic: If (prop_2) is observed, keep it until (prop_1), but do not do (prop_3).`
- label_norm: `((prop_2 until prop_1) or negation prop_3)`
- pred_norm: `((prop_2 until prop_1) and negation prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -2,5 +2,5 @@
 until
 prop_1)
-or
+and
 negation
 prop_3)
```

## Case 18

- user: `Transform the following sentence into Signal Temporal logic: In the event that (prop_2), and (prop_3), then in response (prop_1).`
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

## Case 19

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that if (prop_1) then the following condition is true: (prop_2).`
- label_norm: `globally (prop_1 imply finally prop_2)`
- pred_norm: `globally (prop_1 imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -2,4 +2,3 @@
 (prop_1
 imply
-finally
 prop_2)
```

## Case 20

- user: `Transform the following sentence into Signal Temporal logic: On condition that the transition action that (prop_3) is observed and (prop_1) then (prop_2).`
- label_norm: `globally ((prop_3 and prop_1) imply finally prop_2)`
- pred_norm: `globally ((prop_3 and prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-finally
 prop_2)
```

## Case 21

- user: `Transform the following sentence into Signal Temporal logic: Globally, if (prop_2), and (prop_3) then all of the following conditions are true: (prop_1).`
- label_norm: `globally ((prop_2 and prop_3) imply finally prop_1)`
- pred_norm: `globally ((prop_2 and prop_3) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-finally
 prop_1)
```

## Case 22

- user: `Transform the following sentence into Signal Temporal logic: Globally, if (prop_3) and (prop_2) then in response (prop_1).`
- label_norm: `globally ((prop_3 and prop_2) imply finally prop_1)`
- pred_norm: `globally ((prop_3 and prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_1)
```

## Case 23

- user: `Transform the following sentence into Signal Temporal logic: If (prop_2) and (prop_1) then (prop_3).`
- label_norm: `((prop_2 and prop_1) imply prop_3)`
- pred_norm: `globally ((prop_2 and prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -1,2 +1,3 @@
+globally
 ((prop_2
 and
```

## Case 24

- user: `Transform the following sentence into Signal Temporal logic: In the case (prop_1) or (prop_3) then all of the following conditions hold: (prop_2).`
- label_norm: `globally ((prop_1 or prop_3) imply globally prop_2)`
- pred_norm: `globally ((prop_1 or prop_3) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-globally
 prop_2)
```

## Case 25

- user: `Transform the following sentence into Signal Temporal logic: Globally, during the interval that (prop_2), and (prop_1), then (prop_3).`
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

## Case 26

- user: `Transform the following sentence into Signal Temporal logic: If (prop_2) is equivalent to (prop_1) or if (prop_3) then (prop_4).`
- label_norm: `(((prop_2 equal prop_1) or prop_3) imply prop_4)`
- pred_norm: `((prop_2 equal prop_1) or (prop_3 imply prop_4))`

```diff
--- label_norm
+++ pred_norm
@@ -1,7 +1,7 @@
-(((prop_2
+((prop_2
 equal
 prop_1)
 or
-prop_3)
+(prop_3
 imply
-prop_4)
+prop_4))
```

## Case 27

- user: `Transform the following sentence into Signal Temporal logic: In case that (prop_1) or (prop_2), then all of the following conditions hold: (prop_3).`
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

## Case 28

- user: `Transform the following sentence into Signal Temporal logic: Everytime when (prop_3), or the scenario that (prop_2) is observed then in response (prop_1).`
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

## Case 29

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that when (prop_3) and (prop_2) then in response (prop_1).`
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

## Case 30

- user: `Transform the following sentence into Signal Temporal logic: As soon as (prop_2), and (prop_3) then the following condition is true: (prop_1).`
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

## Case 31

- user: `Transform the following sentence into Signal Temporal logic: Start by (prop_1). Then, (prop_3). Lastly, (prop_2).`
- label_norm: `(prop_1 imply (prop_3 imply prop_2))`
- pred_norm: `((prop_1 until prop_3) until prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,5 +1,5 @@
-(prop_1
-imply
-(prop_3
-imply
-prop_2))
+((prop_1
+until
+prop_3)
+until
+prop_2)
```

## Case 32

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that while (prop_3), or (prop_1) then the following condition is true: (prop_2).`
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

## Case 33

- user: `Transform the following sentence into Signal Temporal logic: Globally, everytime when (prop_1) or (prop_3), then there will eventually exist a certain time point in the future before the end of the execution, at which (prop_2).`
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

## Case 34

- user: `Transform the following sentence into Signal Temporal logic: Globally, when (prop_3), and (prop_1), then the following condition is true: (prop_2).`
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

## Case 35

- user: `Transform the following sentence into Signal Temporal logic: If (prop_1) and (prop_3), then (prop_2).`
- label_norm: `((prop_1 and prop_3) imply prop_2)`
- pred_norm: `globally ((prop_1 and prop_3) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,2 +1,3 @@
+globally
 ((prop_1
 and
```

## Case 36

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that when the transition action that (prop_3), and (prop_1) then the following condition holds: (prop_2).`
- label_norm: `globally ((prop_3 and prop_1) imply finally prop_2)`
- pred_norm: `globally ((prop_3 and prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-finally
 prop_2)
```

## Case 37

- user: `Transform the following sentence into Signal Temporal logic: As soon as (prop_1), and (prop_2) then all of the following conditions are true: (prop_3).`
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

## Case 38

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that when (prop_3), and (prop_1), (prop_2).`
- label_norm: `globally ((prop_3 and prop_1) imply finally (globally prop_2))`
- pred_norm: `globally ((prop_3 and prop_1) imply globally (finally prop_2))`

```diff
--- label_norm
+++ pred_norm
@@ -4,5 +4,5 @@
 prop_1)
 imply
-finally
-(globally
+globally
+(finally
 prop_2))
```

## Case 39

- user: `Transform the following sentence into Signal Temporal logic: guarantee that you (prop_1) and (prop_2)`
- label_norm: `globally (prop_1 and prop_2)`
- pred_norm: `finally (prop_1 and prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,3 +1,3 @@
-globally
+finally
 (prop_1
 and
```

## Case 40

- user: `Transform the following sentence into Signal Temporal logic: Globally, whenever the event that (prop_1) occurs and the transition action that (prop_2) gets observed then all of the following conditions hold: at a certain moment in the coming 8598 to 16544 time units (prop_3).`
- label_norm: `globally ((prop_1 and prop_2) imply finally [8598,16544] prop_3)`
- pred_norm: `globally ((prop_1 and prop_2) imply finally [8598,16544] (globally prop_3))`

```diff
--- label_norm
+++ pred_norm
@@ -6,3 +6,4 @@
 finally
 [8598,16544]
-prop_3)
+(globally
+prop_3))
```

## Case 41

- user: `Transform the following sentence into Signal Temporal logic: Globally, while (prop_1) or (prop_2) then the following condition holds: (prop_3).`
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

## Case 42

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that while (prop_2), or (prop_1) then the following condition is true: (prop_3).`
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

## Case 43

- user: `Transform the following sentence into Signal Temporal logic: If the event (prop_2) happens, then (prop_3) will happen and (prop_1) will happen without any delay.`
- label_norm: `globally ((prop_2 and prop_3) imply prop_1)`
- pred_norm: `globally (prop_2 imply (prop_3 and prop_1))`

```diff
--- label_norm
+++ pred_norm
@@ -1,6 +1,6 @@
 globally
-((prop_2
+(prop_2
+imply
+(prop_3
 and
-prop_3)
-imply
-prop_1)
+prop_1))
```

## Case 44

- user: `Transform the following sentence into Signal Temporal logic: at some time (prop_1) and do not (prop_2)`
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

## Case 45

- user: `Transform the following sentence into Signal Temporal logic: During the interval that (prop_1) and (prop_2) then all of the following conditions are true: (prop_3).`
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

## Case 46

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that everytime when (prop_2), and (prop_1) then the following condition is true: (prop_3).`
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

## Case 47

- user: `Transform the following sentence into Signal Temporal logic: at any time (prop_1) and do not (prop_2)`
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

## Case 48

- user: `Transform the following sentence into Signal Temporal logic: don't (prop_1) or at any time (prop_2)`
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

## Case 49

- user: `Transform the following sentence into Signal Temporal logic: whenever (prop_1) and do not (prop_2)`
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

## Case 50

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that while (prop_1), and (prop_2) then the following condition holds: (prop_3).`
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

## Case 51

- user: `Transform the following sentence into Signal Temporal logic: (prop_1) until don't (prop_2)`
- label_norm: `(prop_1 until negation (finally prop_2))`
- pred_norm: `(prop_1 until negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -2,4 +2,3 @@
 until
 negation
-(finally
-prop_2))
+prop_2)
```

## Case 52

- user: `Transform the following sentence into Signal Temporal logic: During the interval that (prop_3), and (prop_1), then (prop_2).`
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

## Case 53

- user: `Transform the following sentence into Signal Temporal logic: If (prop_3) happens, then keep (prop_6) to be true until (prop_5) in the next 300 time units, otherwise, if (prop_4) then (prop_1) and if (prop_7) then (prop_2).`
- label_norm: `((prop_3 imply (prop_6 until [0,300] prop_5)) or ((prop_4 imply prop_1) and (prop_7 imply prop_2)))`
- pred_norm: `(((prop_3 imply prop_6) until [0,300] prop_5) or ((prop_4 imply prop_1) and (prop_7 imply prop_2)))`

```diff
--- label_norm
+++ pred_norm
@@ -1,8 +1,8 @@
-((prop_3
+(((prop_3
 imply
-(prop_6
+prop_6)
 until
 [0,300]
-prop_5))
+prop_5)
 or
 ((prop_4
```

## Case 54

- user: `Transform the following sentence into Signal Temporal logic: If (prop_3) or the transition action (prop_1) is detected, then (prop_2).`
- label_norm: `globally ((prop_3 or prop_1) imply globally prop_2)`
- pred_norm: `globally ((prop_3 or prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_2)
```

## Case 55

- user: `Transform the following sentence into Signal Temporal logic: In case that the scenario that (prop_3) occurs, or (prop_1) then all of the following conditions hold: (prop_2).`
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

## Case 56

- user: `Transform the following sentence into Signal Temporal logic: Everytime when (prop_2), or (prop_1) then all of the following conditions hold: (prop_3).`
- label_norm: `globally ((prop_2 or prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 or prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 57

- user: `Transform the following sentence into Signal Temporal logic: (prop_1) and then (prop_2).`
- label_norm: `(prop_1 imply prop_2)`
- pred_norm: `prop_1 until prop_2`

```diff
--- label_norm
+++ pred_norm
@@ -1,3 +1,3 @@
-(prop_1
-imply
-prop_2)
+prop_1
+until
+prop_2
```

## Case 58

- user: `Transform the following sentence into Signal Temporal logic: If (prop_2), and (prop_1) then all of the following conditions hold: (prop_3).`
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

## Case 59

- user: `Transform the following sentence into Signal Temporal logic: Whenever (prop_1) then the following condition is true: (prop_2).`
- label_norm: `globally (finally prop_1 imply prop_2)`
- pred_norm: `globally (prop_1 imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,5 +1,4 @@
 globally
-(finally
-prop_1
+(prop_1
 imply
 prop_2)
```

## Case 60

- user: `Transform the following sentence into Signal Temporal logic: When (prop_3), or (prop_1), then all of the following conditions are true: (prop_2).`
- label_norm: `globally ((prop_3 or prop_1) imply globally prop_2)`
- pred_norm: `globally ((prop_3 or prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_2)
```

## Case 61

- user: `Transform the following sentence into Signal Temporal logic: During the interval that the event that (prop_3) does not get detected, and (prop_1), then all of the following conditions are true: (prop_2).`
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

## Case 62

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that if (prop_2), and the scenario that (prop_3) doesn't occur, then in response there will eventually exist sometime in the future before the end of the execution, at which (prop_1).`
- label_norm: `globally ((prop_2 and prop_3) imply finally (globally prop_1))`
- pred_norm: `globally ((prop_2 and prop_3) imply finally prop_1)`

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

## Case 63

- user: `Transform the following sentence into Signal Temporal logic: Globally, everytime when (prop_1) and (prop_3) then all of the following conditions hold: (prop_2).`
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

## Case 64

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that in case that (prop_3) or (prop_2) then (prop_1).`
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

## Case 65

- user: `Transform the following sentence into Signal Temporal logic: As soon as (prop_1), and (prop_3), then the following condition holds: (prop_2).`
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

## Case 66

- user: `Transform the following sentence into Signal Temporal logic: never (prop_1) or don't (prop_2)`
- label_norm: `globally (negation prop_1 or negation (finally prop_2))`
- pred_norm: `globally (negation prop_1 or negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 or
 negation
-(finally
-prop_2))
+prop_2)
```

## Case 67

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that when (prop_3), and (prop_2), then the following condition is true: (prop_1).`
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

## Case 68

- user: `Transform the following sentence into Signal Temporal logic: do not (prop_1) or whenever (prop_2)`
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

## Case 69

- user: `Transform the following sentence into Signal Temporal logic: Globally, whenever (prop_2), or (prop_3), then all of the following conditions are true: (prop_1).`
- label_norm: `globally ((prop_2 or prop_3) imply finally prop_1)`
- pred_norm: `globally ((prop_2 or prop_3) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-finally
 prop_1)
```

## Case 70

- user: `Transform the following sentence into Signal Temporal logic: During the interval that (prop_1) then all of the following conditions are true: (prop_2).`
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

## Case 71

- user: `Transform the following sentence into Signal Temporal logic: whenever (prop_1) or don't (prop_2)`
- label_norm: `finally (prop_1 or negation (finally prop_2))`
- pred_norm: `finally (prop_1 or negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -3,4 +3,3 @@
 or
 negation
-(finally
-prop_2))
+prop_2)
```

## Case 72

- user: `Transform the following sentence into Signal Temporal logic: In the case (prop_3) or (prop_1) then (prop_2).`
- label_norm: `globally ((prop_3 or prop_1) imply globally prop_2)`
- pred_norm: `globally ((prop_3 or prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_2)
```

## Case 73

- user: `Transform the following sentence into Signal Temporal logic: don't (prop_1) and repeatedly (prop_2)`
- label_norm: `negation (prop_1 and globally (finally prop_2))`
- pred_norm: `negation (finally prop_1 and globally (finally prop_2))`

```diff
--- label_norm
+++ pred_norm
@@ -1,4 +1,5 @@
 negation
-(prop_1
+(finally
+prop_1
 and
 globally
```

## Case 74

- user: `Transform the following sentence into Signal Temporal logic: do not (prop_1) until at some time (prop_2)`
- label_norm: `negation (finally prop_1 until finally prop_2)`
- pred_norm: `negation (prop_1 until finally prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,5 +1,4 @@
 negation
-(finally
-prop_1
+(prop_1
 until
 finally
```

## Case 75

- user: `Transform the following sentence into Signal Temporal logic: when possible (prop_1) and don't (prop_2)`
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

## Case 76

- user: `Transform the following sentence into Signal Temporal logic: Globally, if (prop_3) and (prop_2), then all of the following conditions hold: (prop_1).`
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

## Case 77

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that whenever (prop_1) and (prop_3), then the following condition holds: (prop_2).`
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

## Case 78

- user: `Transform the following sentence into Signal Temporal logic: If (prop_6) happens, then keep (prop_1) to be true until (prop_2) in the next 989 time units, otherwise, if (prop_4) then (prop_5) and if (prop_3) then (prop_7).`
- label_norm: `((prop_6 imply (prop_1 until [0,989] prop_2)) or ((prop_4 imply prop_5) and (prop_3 imply prop_7)))`
- pred_norm: `(((prop_6 imply prop_1) until [0,989] prop_2) or ((prop_4 imply prop_5) and (prop_3 imply prop_7)))`

```diff
--- label_norm
+++ pred_norm
@@ -1,8 +1,8 @@
-((prop_6
+(((prop_6
 imply
-(prop_1
+prop_1)
 until
 [0,989]
-prop_2))
+prop_2)
 or
 ((prop_4
```

## Case 79

- user: `Transform the following sentence into Signal Temporal logic: Globally, everytime when (prop_2) or (prop_1), then there will eventually exist a certain time point in the future before the end of the execution, at which (prop_3).`
- label_norm: `globally ((prop_2 or prop_1) imply finally (globally prop_3))`
- pred_norm: `globally ((prop_2 or prop_1) imply finally prop_3)`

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

## Case 80

- user: `Transform the following sentence into Signal Temporal logic: When (prop_2) or the event that (prop_1) gets detected, then the following condition holds: (prop_3).`
- label_norm: `globally ((prop_2 or prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 or prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 81

- user: `Transform the following sentence into Signal Temporal logic: Globally, in case that the transition action that (prop_1) is observed, or the event that (prop_3) occurs then in response (prop_2).`
- label_norm: `globally ((prop_1 or prop_3) imply globally prop_2)`
- pred_norm: `globally ((prop_1 or prop_3) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-globally
 prop_2)
```

## Case 82

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that in case that (prop_1), then all of the following conditions hold: (prop_2).`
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

## Case 83

- user: `Transform the following sentence into Signal Temporal logic: If (prop_2), and (prop_3), then the following condition holds: ultimately at a certain moment in the future before the simulation ends, (prop_1).`
- label_norm: `globally ((prop_2 and prop_3) imply finally prop_1)`
- pred_norm: `globally ((prop_2 and prop_3) imply finally (globally prop_1))`

```diff
--- label_norm
+++ pred_norm
@@ -5,3 +5,4 @@
 imply
 finally
-prop_1)
+(globally
+prop_1))
```

## Case 84

- user: `Transform the following sentence into Signal Temporal logic: Globally, whenever (prop_3), or (prop_2), then all of the following conditions are true: (prop_1).`
- label_norm: `globally ((prop_3 or prop_2) imply finally prop_1)`
- pred_norm: `globally ((prop_3 or prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_1)
```

## Case 85

- user: `Transform the following sentence into Signal Temporal logic: Globally, everytime when (prop_3), and (prop_1), then the following condition holds: eventually there will have to be a certain time instant in the future, at which (prop_2).`
- label_norm: `globally ((prop_3 and prop_1) imply finally (globally prop_2))`
- pred_norm: `globally ((prop_3 and prop_1) imply finally prop_2)`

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

## Case 86

- user: `Transform the following sentence into Signal Temporal logic: Guarantee to (prop_1)`
- label_norm: `finally prop_1`
- pred_norm: `globally prop_1`

```diff
--- label_norm
+++ pred_norm
@@ -1,2 +1,2 @@
-finally
+globally
 prop_1
```

## Case 87

- user: `Transform the following sentence into Signal Temporal logic: never (prop_1) or do not (prop_2)`
- label_norm: `globally (negation prop_1 or negation (finally prop_2))`
- pred_norm: `globally (negation prop_1 or negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 or
 negation
-(finally
-prop_2))
+prop_2)
```

## Case 88

- user: `Transform the following sentence into Signal Temporal logic: whenever (prop_1) and do not (prop_2)`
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

## Case 89

- user: `Transform the following sentence into Signal Temporal logic: forever (prop_1) and do not (prop_2)`
- label_norm: `globally (prop_1 and negation (finally prop_2))`
- pred_norm: `globally (prop_1 and negation prop_2)`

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

## Case 90

- user: `Transform the following sentence into Signal Temporal logic: Once (prop_2), (prop_1).`
- label_norm: `(finally prop_2 imply prop_1)`
- pred_norm: `(prop_2 imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -1,4 +1,3 @@
-(finally
-prop_2
+(prop_2
 imply
 prop_1)
```

## Case 91

- user: `Transform the following sentence into Signal Temporal logic: While (prop_3) and (prop_1) are happening, the scenario (prop_2) should be observed within the next 2121 to 9955 time units.`
- label_norm: `globally ((prop_3 and prop_1) imply finally [2121,9955] prop_2)`
- pred_norm: `globally ((prop_3 and prop_1) imply globally [2121,9955] prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,5 +4,5 @@
 prop_1)
 imply
-finally
+globally
 [2121,9955]
 prop_2)
```

## Case 92

- user: `Transform the following sentence into Signal Temporal logic: In the case (prop_1), then (prop_2).`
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

## Case 93

- user: `Transform the following sentence into Signal Temporal logic: When (prop_2) or the transition action that (prop_3) gets detected then all of the following conditions hold: (prop_1).`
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

## Case 94

- user: `Transform the following sentence into Signal Temporal logic: Globally, everytime when (prop_1) or (prop_3), then in response (prop_2).`
- label_norm: `globally ((prop_1 or prop_3) imply globally prop_2)`
- pred_norm: `globally ((prop_1 or prop_3) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-globally
 prop_2)
```

## Case 95

- user: `Transform the following sentence into Signal Temporal logic: During the interval that (prop_2) and (prop_1) then all of the following conditions are true: (prop_3).`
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

## Case 96

- user: `Transform the following sentence into Signal Temporal logic: In the case the scenario that (prop_3) and (prop_2), then all of the following conditions hold: eventually there ought to be a time in the future before the end of the execution, at which (prop_1).`
- label_norm: `globally ((prop_3 and prop_2) imply finally (globally prop_1))`
- pred_norm: `globally ((prop_3 and prop_2) imply finally prop_1)`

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

## Case 97

- user: `Transform the following sentence into Signal Temporal logic: Globally, while (prop_3), and (prop_1) then in response (prop_2).`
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

## Case 98

- user: `Transform the following sentence into Signal Temporal logic: Everytime when (prop_2), or (prop_1), then (prop_3).`
- label_norm: `globally ((prop_2 or prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 or prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 99

- user: `Transform the following sentence into Signal Temporal logic: Globally, in case that (prop_1), and (prop_2) then all of the following conditions hold: there needs to exist a time within 63 to 90 time units, at which (prop_3).`
- label_norm: `globally ((prop_1 and prop_2) imply finally [63,90] (globally prop_3))`
- pred_norm: `globally ((prop_1 and prop_2) imply finally [63,90] prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -6,4 +6,3 @@
 finally
 [63,90]
-(globally
-prop_3))
+prop_3)
```

## Case 100

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that when the transition action that (prop_3), and (prop_2) then the following condition holds: (prop_1).`
- label_norm: `globally ((prop_3 and prop_2) imply finally prop_1)`
- pred_norm: `globally ((prop_3 and prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_1)
```

## Case 101

- user: `Transform the following sentence into Signal Temporal logic: If (prop_2), and (prop_1) then all of the following conditions hold: (prop_3).`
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

## Case 102

- user: `Transform the following sentence into Signal Temporal logic: (prop_3). Once (prop_1), (prop_2)`
- label_norm: `(prop_3 and (prop_1 until prop_2))`
- pred_norm: `(prop_3 and (prop_1 imply prop_2))`

```diff
--- label_norm
+++ pred_norm
@@ -2,4 +2,4 @@
 and
 (prop_1
-until
+imply
 prop_2))
```

## Case 103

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

## Case 104

- user: `Transform the following sentence into Signal Temporal logic: Globally, during the interval that (prop_3) or the event that (prop_2) doesn't get observed, then all of the following conditions are true: (prop_1).`
- label_norm: `globally ((prop_3 or prop_2) imply finally prop_1)`
- pred_norm: `globally ((prop_3 or prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_1)
```

## Case 105

- user: `Transform the following sentence into Signal Temporal logic: In case that the event that (prop_3) happens and (prop_2), then the following condition holds: (prop_1).`
- label_norm: `globally ((prop_3 and prop_2) imply finally prop_1)`
- pred_norm: `globally ((prop_3 and prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_1)
```

## Case 106

- user: `Transform the following sentence into Signal Temporal logic: During the interval that (prop_3), and (prop_1), then (prop_2).`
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

## Case 107

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that in case that (prop_1) and (prop_3), then the following condition holds: (prop_2).`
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

## Case 108

- user: `Transform the following sentence into Signal Temporal logic: If (prop_1) or the transition action (prop_2) is detected, then (prop_3).`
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

## Case 109

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that in case that (prop_3), and (prop_2) then in response (prop_1).`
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

## Case 110

- user: `Transform the following sentence into Signal Temporal logic: Globally, when (prop_1), and (prop_2), then the following condition is true: (prop_3).`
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

## Case 111

- user: `Transform the following sentence into Signal Temporal logic: If (prop_1) happens, wait until (prop_2), or else if (prop_4), then (prop_3).`
- label_norm: `((prop_1 until prop_2) or (prop_4 or prop_3))`
- pred_norm: `((prop_1 until prop_2) or (prop_4 imply prop_3))`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,4 @@
 or
 (prop_4
-or
+imply
 prop_3))
```

## Case 112

- user: `Transform the following sentence into Signal Temporal logic: When (prop_1), or (prop_3), then all of the following conditions are true: (prop_2).`
- label_norm: `globally ((prop_1 or prop_3) imply globally prop_2)`
- pred_norm: `globally ((prop_1 or prop_3) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-globally
 prop_2)
```

## Case 113

- user: `Transform the following sentence into Signal Temporal logic: (prop_1) and then (prop_2).`
- label_norm: `(prop_1 imply finally prop_2)`
- pred_norm: `prop_1 until prop_2`

```diff
--- label_norm
+++ pred_norm
@@ -1,4 +1,3 @@
-(prop_1
-imply
-finally
-prop_2)
+prop_1
+until
+prop_2
```

## Case 114

- user: `Transform the following sentence into Signal Temporal logic: It is not the case that if (prop_1) then (prop_2) happens and this scenario will hold until (prop_3).`
- label_norm: `(negation (prop_1 imply prop_2) until prop_3)`
- pred_norm: `negation ((prop_1 imply prop_2) until prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -1,4 +1,4 @@
-(negation
-(prop_1
+negation
+((prop_1
 imply
 prop_2)
```

## Case 115

- user: `Transform the following sentence into Signal Temporal logic: Start by (prop_1). Then, (prop_2). Lastly, (prop_3).`
- label_norm: `(prop_1 imply (prop_2 imply prop_3))`
- pred_norm: `((prop_1 until prop_2) until prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -1,5 +1,5 @@
-(prop_1
-imply
-(prop_2
-imply
-prop_3))
+((prop_1
+until
+prop_2)
+until
+prop_3)
```

## Case 116

- user: `Transform the following sentence into Signal Temporal logic: Once (prop_1), (prop_2) and (prop_3).`
- label_norm: `(finally prop_1 imply (prop_2 and prop_3))`
- pred_norm: `(prop_1 imply (prop_2 and prop_3))`

```diff
--- label_norm
+++ pred_norm
@@ -1,4 +1,3 @@
-(finally
-prop_1
+(prop_1
 imply
 (prop_2
```

## Case 117

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that everytime when the scenario that (prop_2) is observed or (prop_1), then all of the following conditions are true: (prop_3).`
- label_norm: `globally ((prop_2 or prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 or prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 118

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that everytime when the event that (prop_2) gets observed, and (prop_3), then all of the following conditions hold: at a time in the future in the future before the execution ends, (prop_1).`
- label_norm: `globally ((prop_2 and prop_3) imply finally (globally prop_1))`
- pred_norm: `globally ((prop_2 and prop_3) imply finally prop_1)`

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

## Case 119

- user: `Transform the following sentence into Signal Temporal logic: don't (prop_1) or at some time (prop_2)`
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

## Case 120

- user: `Transform the following sentence into Signal Temporal logic: Make (prop_3) happen at some point if (prop_1) is equivalent to (prop_2).`
- label_norm: `((prop_3 equal prop_1) imply finally prop_2)`
- pred_norm: `(finally prop_3 imply (prop_1 equal prop_2))`

```diff
--- label_norm
+++ pred_norm
@@ -1,6 +1,6 @@
-((prop_3
+(finally
+prop_3
+imply
+(prop_1
 equal
-prop_1)
-imply
-finally
-prop_2)
+prop_2))
```

## Case 121

- user: `Transform the following sentence into Signal Temporal logic: During the interval that (prop_1) or (prop_2), then all of the following conditions are true: (prop_3).`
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

## Case 122

- user: `Transform the following sentence into Signal Temporal logic: Globally, whenever (prop_1) or (prop_3), then all of the following conditions are true: (prop_2).`
- label_norm: `globally ((prop_1 or prop_3) imply globally prop_2)`
- pred_norm: `globally ((prop_1 or prop_3) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-globally
 prop_2)
```

## Case 123

- user: `Transform the following sentence into Signal Temporal logic: While (prop_1), (prop_2).`
- label_norm: `globally (prop_1 imply finally prop_2)`
- pred_norm: `globally (prop_1 imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -2,4 +2,3 @@
 (prop_1
 imply
-finally
 prop_2)
```

## Case 124

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that everytime when the transition action that (prop_1) and (prop_3), then all of the following conditions hold: (prop_2).`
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

## Case 125

- user: `Transform the following sentence into Signal Temporal logic: (prop_1) and then (prop_2).`
- label_norm: `(prop_1 imply finally prop_2)`
- pred_norm: `prop_1 until prop_2`

```diff
--- label_norm
+++ pred_norm
@@ -1,4 +1,3 @@
-(prop_1
-imply
-finally
-prop_2)
+prop_1
+until
+prop_2
```

## Case 126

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

## Case 127

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that when (prop_2), or (prop_1) then in response (prop_3).`
- label_norm: `globally ((prop_2 or prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 or prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 128

- user: `Transform the following sentence into Signal Temporal logic: If (prop_1), or the event that (prop_3) gets detected, then all of the following conditions are true: (prop_2).`
- label_norm: `globally ((prop_1 or prop_3) imply globally prop_2)`
- pred_norm: `globally ((prop_1 or prop_3) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-globally
 prop_2)
```

## Case 129

- user: `Transform the following sentence into Signal Temporal logic: Globally, everytime when (prop_2) or (prop_3), then in response (prop_1).`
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

## Case 130

- user: `Transform the following sentence into Signal Temporal logic: whenever (prop_1) or do not (prop_2)`
- label_norm: `finally (prop_1 or negation (finally prop_2))`
- pred_norm: `finally (prop_1 or negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -3,4 +3,3 @@
 or
 negation
-(finally
-prop_2))
+prop_2)
```

## Case 131

- user: `Transform the following sentence into Signal Temporal logic: During the interval that (prop_1), or (prop_3) then (prop_2).`
- label_norm: `globally ((prop_1 or prop_3) imply finally prop_2)`
- pred_norm: `globally ((prop_1 or prop_3) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-finally
 prop_2)
```

## Case 132

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that everytime when (prop_1) or the scenario that (prop_2) is observed then the following condition is true: (prop_3).`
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

## Case 133

- user: `Transform the following sentence into Signal Temporal logic: Globally, in case that (prop_1), and (prop_2) then all of the following conditions hold: there needs to exist a time within 4780 to 6421 time units, at which (prop_3).`
- label_norm: `globally ((prop_1 and prop_2) imply finally [4780,6421] (globally prop_3))`
- pred_norm: `globally ((prop_1 and prop_2) imply finally [4780,6421] prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -6,4 +6,3 @@
 finally
 [4780,6421]
-(globally
-prop_3))
+prop_3)
```

## Case 134

- user: `Transform the following sentence into Signal Temporal logic: Globally, everytime when the event that (prop_2) occurs and (prop_3) then the following condition holds: there needs to ultimately exist a certain time instant in the future before the execution ends, at which (prop_1).`
- label_norm: `globally ((prop_2 and prop_3) imply finally (globally prop_1))`
- pred_norm: `globally ((prop_2 and prop_3) imply finally prop_1)`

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

## Case 135

- user: `Transform the following sentence into Signal Temporal logic: (prop_1). (prop_2) once.`
- label_norm: `(prop_1 and prop_2)`
- pred_norm: `prop_1 and (finally prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,3 +1,4 @@
-(prop_1
+prop_1
 and
+(finally
 prop_2)
```

## Case 136

- user: `Transform the following sentence into Signal Temporal logic: Globally, if (prop_1), and (prop_2), then (prop_3).`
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

## Case 137

- user: `Transform the following sentence into Signal Temporal logic: when possible (prop_1) and do not (prop_2)`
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

## Case 138

- user: `Transform the following sentence into Signal Temporal logic: Globally, whenever the transition action that (prop_3) is detected or the scenario that (prop_2) is detected, then (prop_1).`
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

## Case 139

- user: `Transform the following sentence into Signal Temporal logic: Everytime when (prop_2) and the event that (prop_3) happens then all of the following conditions hold: (prop_1).`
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

## Case 140

- user: `Transform the following sentence into Signal Temporal logic: Globally, while (prop_3) and (prop_1) then the following condition is true: (prop_2).`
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

## Case 141

- user: `Transform the following sentence into Signal Temporal logic: Globally, if (prop_2), and (prop_3) then all of the following conditions are true: (prop_1).`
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

## Case 142

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that when (prop_3) and (prop_1) then in response (prop_2).`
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

## Case 143

- user: `Transform the following sentence into Signal Temporal logic: While (prop_1) and (prop_3) are happening, the scenario (prop_2) should be observed within the next 16 to 64 time units.`
- label_norm: `globally ((prop_1 and prop_3) imply finally [16,64] prop_2)`
- pred_norm: `globally ((prop_1 and prop_3) imply globally [53,57] (finally [16,64] prop_2))`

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
-prop_2)
+prop_2))
```

## Case 144

- user: `Transform the following sentence into Signal Temporal logic: In case that (prop_1) and (prop_3) then all of the following conditions hold: (prop_2).`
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

## Case 145

- user: `Transform the following sentence into Signal Temporal logic: In case that the scenario that (prop_2) gets observed or the scenario that (prop_1) occurs then all of the following conditions hold: (prop_3).`
- label_norm: `globally ((prop_2 or prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 or prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 146

- user: `Transform the following sentence into Signal Temporal logic: In the case (prop_1) and (prop_3) then (prop_2).`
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

## Case 147

- user: `Transform the following sentence into Signal Temporal logic: Globally, everytime when the scenario that (prop_1) is detected and (prop_2), then the following condition is true: (prop_3).`
- label_norm: `globally ((prop_1 and prop_2) imply finally prop_3)`
- pred_norm: `globally ((prop_1 and prop_2) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_3)
```

## Case 148

- user: `Transform the following sentence into Signal Temporal logic: don't (prop_1) means that (prop_2)`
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

## Case 149

- user: `Transform the following sentence into Signal Temporal logic: Globally, if (prop_2), and (prop_3), then all of the following conditions hold: there is a certain moment in the future before the end of the execution, at which (prop_1).`
- label_norm: `globally ((prop_2 and prop_3) imply finally (globally prop_1))`
- pred_norm: `globally ((prop_2 and prop_3) imply finally prop_1)`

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

## Case 150

- user: `Transform the following sentence into Signal Temporal logic: In case that the event that (prop_2) happens and (prop_1), then the following condition holds: (prop_3).`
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

## Case 151

- user: `Transform the following sentence into Signal Temporal logic: Globally, while (prop_1), or (prop_2) then (prop_3).`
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

## Case 152

- user: `Transform the following sentence into Signal Temporal logic: Globally, in case that (prop_2) and (prop_1) then the following condition is true: (prop_3).`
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

## Case 153

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that everytime when (prop_3) or (prop_2), then the following condition is true: (prop_1).`
- label_norm: `globally ((prop_3 or prop_2) imply finally prop_1)`
- pred_norm: `globally ((prop_3 or prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_1)
```

## Case 154

- user: `Transform the following sentence into Signal Temporal logic: at any time (prop_1) and don't (prop_2)`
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

## Case 155

- user: `Transform the following sentence into Signal Temporal logic: whenever (prop_1) until don't (prop_2)`
- label_norm: `finally (prop_1 until negation (finally prop_2))`
- pred_norm: `finally (prop_1 until negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -3,4 +3,3 @@
 until
 negation
-(finally
-prop_2))
+prop_2)
```

## Case 156

- user: `Transform the following sentence into Signal Temporal logic: If (prop_1), or (prop_3), then the following condition is true: (prop_2).`
- label_norm: `globally ((prop_1 or prop_3) imply globally prop_2)`
- pred_norm: `globally ((prop_1 or prop_3) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-globally
 prop_2)
```

## Case 157

- user: `Transform the following sentence into Signal Temporal logic: Whenever (prop_3) or (prop_1), then all of the following conditions are true: (prop_2).`
- label_norm: `globally ((prop_3 or prop_1) imply globally prop_2)`
- pred_norm: `globally ((prop_3 or prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_2)
```

## Case 158

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that while (prop_1) and (prop_3), then the following condition is true: (prop_2).`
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

## Case 159

- user: `Transform the following sentence into Signal Temporal logic: While (prop_1) then in response (prop_2).`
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

## Case 160

- user: `Transform the following sentence into Signal Temporal logic: You need to wait until (prop_1) before (prop_2).`
- label_norm: `(prop_1 until prop_2)`
- pred_norm: `(negation prop_1 until prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,3 +1,4 @@
-(prop_1
+(negation
+prop_1
 until
 prop_2)
```

## Case 161

- user: `Transform the following sentence into Signal Temporal logic: Everytime when (prop_2) and the scenario that (prop_1) does not get observed, then the following condition is true: (prop_3).`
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

## Case 162

- user: `Transform the following sentence into Signal Temporal logic: During the interval that (prop_1) then all of the following conditions hold: (prop_2).`
- label_norm: `globally (prop_1 imply finally prop_2)`
- pred_norm: `globally (prop_1 imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -2,4 +2,3 @@
 (prop_1
 imply
-finally
 prop_2)
```

## Case 163

- user: `Transform the following sentence into Signal Temporal logic: In the case (prop_1), and (prop_3) then all of the following conditions hold: (prop_2).`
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

## Case 164

- user: `Transform the following sentence into Signal Temporal logic: If (prop_5) happens, then keep (prop_4) to be true until (prop_2) in the next 300 time units, otherwise, if (prop_1) then (prop_3) and if (prop_7) then (prop_6).`
- label_norm: `((prop_5 imply (prop_4 until [0,300] prop_2)) or ((prop_1 imply prop_3) and (prop_7 imply prop_6)))`
- pred_norm: `(((prop_5 imply prop_4) until [0,300] prop_2) or ((prop_1 imply prop_3) and (prop_7 imply prop_6)))`

```diff
--- label_norm
+++ pred_norm
@@ -1,8 +1,8 @@
-((prop_5
+(((prop_5
 imply
-(prop_4
+prop_4)
 until
 [0,300]
-prop_2))
+prop_2)
 or
 ((prop_1
```

## Case 165

- user: `Transform the following sentence into Signal Temporal logic: In the case (prop_1) or (prop_2) then (prop_3).`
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

## Case 166

- user: `Transform the following sentence into Signal Temporal logic: If the scenario that (prop_2) is detected then (prop_1).`
- label_norm: `(prop_2 imply prop_1)`
- pred_norm: `globally (prop_2 imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -1,2 +1,3 @@
+globally
 (prop_2
 imply
```

## Case 167

- user: `Transform the following sentence into Signal Temporal logic: Everytime when (prop_2) and the event that (prop_3) takes place then the following condition is true: (prop_1).`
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

## Case 168

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that while (prop_3), and (prop_1) then the following condition holds: (prop_2).`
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

## Case 169

- user: `Transform the following sentence into Signal Temporal logic: While (prop_3) and (prop_1) are happening, the scenario (prop_2) should be observed within the next 1474 to 8384 time units.`
- label_norm: `globally ((prop_3 and prop_1) imply globally [53,57] (finally [1474,8384] prop_2))`
- pred_norm: `globally ((prop_3 and prop_1) imply globally [1474,8384] prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -5,6 +5,4 @@
 imply
 globally
-[53,57]
-(finally
 [1474,8384]
-prop_2))
+prop_2)
```

## Case 170

- user: `Transform the following sentence into Signal Temporal logic: Globally, while (prop_3) and (prop_2) then the following condition holds: (prop_1).`
- label_norm: `globally ((prop_3 and prop_2) imply finally prop_1)`
- pred_norm: `globally ((prop_3 and prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_1)
```

## Case 171

- user: `Transform the following sentence into Signal Temporal logic: Globally, in case that (prop_1) or (prop_2) then in response (prop_3).`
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

## Case 172

- user: `Transform the following sentence into Signal Temporal logic: (prop_1) or don't (prop_2)`
- label_norm: `(prop_1 or negation (finally prop_2))`
- pred_norm: `(prop_1 or negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -2,4 +2,3 @@
 or
 negation
-(finally
-prop_2))
+prop_2)
```

## Case 173

- user: `Transform the following sentence into Signal Temporal logic: Globally, in case that (prop_3) or (prop_2) then in response (prop_1).`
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

## Case 174

- user: `Transform the following sentence into Signal Temporal logic: Globally, when (prop_1), and (prop_3), then (prop_2).`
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

## Case 175

- user: `Transform the following sentence into Signal Temporal logic: Globally, while (prop_3), and (prop_1) then in response (prop_2).`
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

## Case 176

- user: `Transform the following sentence into Signal Temporal logic: Globally, when (prop_3), or the event that (prop_2) is detected then (prop_1).`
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

## Case 177

- user: `Transform the following sentence into Signal Temporal logic: As soon as (prop_1), and (prop_3), then the following condition holds: (prop_2).`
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

## Case 178

- user: `Transform the following sentence into Signal Temporal logic: In the event that (prop_1), and (prop_2) then all of the following conditions hold: (prop_3).`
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

## Case 179

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that everytime when (prop_3) or the scenario that (prop_1) is observed then the following condition is true: (prop_2).`
- label_norm: `globally ((prop_3 or prop_1) imply globally prop_2)`
- pred_norm: `globally ((prop_3 or prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_2)
```

## Case 180

- user: `Transform the following sentence into Signal Temporal logic: Globally, everytime when the scenario that (prop_2) is detected and (prop_3), then the following condition is true: (prop_1).`
- label_norm: `globally ((prop_2 and prop_3) imply finally prop_1)`
- pred_norm: `globally ((prop_2 and prop_3) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-finally
 prop_1)
```

## Case 181

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that whenever (prop_3) or the scenario that (prop_2) gets observed, then all of the following conditions hold: (prop_1).`
- label_norm: `globally ((prop_3 or prop_2) imply finally prop_1)`
- pred_norm: `globally ((prop_3 or prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_1)
```

## Case 182

- user: `Transform the following sentence into Signal Temporal logic: Whenever (prop_1) or (prop_2), then all of the following conditions are true: (prop_3).`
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

## Case 183

- user: `Transform the following sentence into Signal Temporal logic: don't (prop_1) and at some time (prop_2)`
- label_norm: `negation (prop_1 and finally prop_2)`
- pred_norm: `negation (finally prop_1 and finally prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,4 +1,5 @@
 negation
-(prop_1
+(finally
+prop_1
 and
 finally
```

## Case 184

- user: `Transform the following sentence into Signal Temporal logic: On condition that the transition action that (prop_2) is observed and (prop_3) then (prop_1).`
- label_norm: `globally ((prop_2 and prop_3) imply finally prop_1)`
- pred_norm: `globally ((prop_2 and prop_3) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-finally
 prop_1)
```

## Case 185

- user: `Transform the following sentence into Signal Temporal logic: In case that (prop_3), and (prop_2), then all of the following conditions are true: (prop_1).`
- label_norm: `globally ((prop_3 and prop_2) imply finally prop_1)`
- pred_norm: `globally ((prop_3 and prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_1)
```

## Case 186

- user: `Transform the following sentence into Signal Temporal logic: Globally, in case that the scenario that (prop_2) is detected, and (prop_1) then in response (prop_3).`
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

## Case 187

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

## Case 188

- user: `Transform the following sentence into Signal Temporal logic: In the case (prop_2), and (prop_1), then (prop_3).`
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

## Case 189

- user: `Transform the following sentence into Signal Temporal logic: Globally, while (prop_1), and (prop_3), (prop_2).`
- label_norm: `globally ((prop_1 and prop_3) imply finally (globally prop_2))`
- pred_norm: `globally ((prop_1 and prop_3) imply globally (finally prop_2))`

```diff
--- label_norm
+++ pred_norm
@@ -4,5 +4,5 @@
 prop_3)
 imply
-finally
-(globally
+globally
+(finally
 prop_2))
```

## Case 190

- user: `Transform the following sentence into Signal Temporal logic: During the interval that (prop_3) or (prop_1), then all of the following conditions are true: (prop_2).`
- label_norm: `globally ((prop_3 or prop_1) imply globally prop_2)`
- pred_norm: `globally ((prop_3 or prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_2)
```

## Case 191

- user: `Transform the following sentence into Signal Temporal logic: In the event that (prop_2), and (prop_3) then all of the following conditions hold: (prop_1).`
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

## Case 192

- user: `Transform the following sentence into Signal Temporal logic: While (prop_3) and (prop_1) are happening, the scenario (prop_2) should be observed within the next 16 to 64 time units.`
- label_norm: `globally ((prop_3 and prop_1) imply globally [53,57] (finally [16,64] prop_2))`
- pred_norm: `globally ((prop_3 and prop_1) imply globally [16,64] prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -5,6 +5,4 @@
 imply
 globally
-[53,57]
-(finally
 [16,64]
-prop_2))
+prop_2)
```

## Case 193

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

## Case 194

- user: `Transform the following sentence into Signal Temporal logic: Globally, when (prop_1), and (prop_2), then (prop_3).`
- label_norm: `globally ((prop_1 and prop_2) imply finally prop_3)`
- pred_norm: `globally ((prop_1 and prop_2) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_3)
```

## Case 195

- user: `Transform the following sentence into Signal Temporal logic: don't (prop_1) and whenever (prop_2)`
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

## Case 196

- user: `Transform the following sentence into Signal Temporal logic: Whenever (prop_3), and the event that (prop_2) is observed then (prop_1).`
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

## Case 197

- user: `Transform the following sentence into Signal Temporal logic: Globally, in case that the transition action that (prop_3) is observed, or the event that (prop_1) occurs then in response (prop_2).`
- label_norm: `globally ((prop_3 or prop_1) imply globally prop_2)`
- pred_norm: `globally ((prop_3 or prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_2)
```

## Case 198

- user: `Transform the following sentence into Signal Temporal logic: do not (prop_1) or at any time (prop_2)`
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

## Case 199

- user: `Transform the following sentence into Signal Temporal logic: While (prop_2) and (prop_3), then (prop_1).`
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

## Case 200

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that whenever (prop_1), and (prop_2), then in response (prop_3).`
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

## Case 201

- user: `Transform the following sentence into Signal Temporal logic: Globally, in case that (prop_1), and (prop_3) then all of the following conditions hold: there needs to exist a time within 63 to 90 time units, at which (prop_2).`
- label_norm: `globally ((prop_1 and prop_3) imply finally [63,90] (globally prop_2))`
- pred_norm: `globally ((prop_1 and prop_3) imply finally [63,90] prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -6,4 +6,3 @@
 finally
 [63,90]
-(globally
-prop_2))
+prop_2)
```

## Case 202

- user: `Transform the following sentence into Signal Temporal logic: when possible (prop_1) until don't (prop_2)`
- label_norm: `finally (prop_1 until negation (finally prop_2))`
- pred_norm: `finally (prop_1 until negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -3,4 +3,3 @@
 until
 negation
-(finally
-prop_2))
+prop_2)
```

## Case 203

- user: `Transform the following sentence into Signal Temporal logic: The following condition is true every time (prop_1) happens: eventually (prop_2) will happen within 20 to 47 time units.`
- label_norm: `globally (prop_1 imply globally [36,57] (finally [20,47] prop_2))`
- pred_norm: `globally (prop_1 imply globally [20,47] (finally prop_2))`

```diff
--- label_norm
+++ pred_norm
@@ -3,6 +3,5 @@
 imply
 globally
-[36,57]
+[20,47]
 (finally
-[20,47]
 prop_2))
```

## Case 204

- user: `Transform the following sentence into Signal Temporal logic: Everytime when (prop_1), or the scenario that (prop_2) is observed then in response (prop_3).`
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

## Case 205

- user: `Transform the following sentence into Signal Temporal logic: While (prop_3), and (prop_2) then all of the following conditions are true: finally there will have to be a certain time point in the future before the simulation ends, at which (prop_1).`
- label_norm: `globally ((prop_3 and prop_2) imply finally (globally prop_1))`
- pred_norm: `globally ((prop_3 and prop_2) imply finally prop_1)`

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

## Case 206

- user: `Transform the following sentence into Signal Temporal logic: If (prop_3) happens, then keep (prop_6) to be true until (prop_5) in the next 832 time units, otherwise, if (prop_4) then (prop_1) and if (prop_7) then (prop_2).`
- label_norm: `((prop_3 imply (prop_6 until [0,832] prop_5)) or ((prop_4 imply prop_1) and (prop_7 imply prop_2)))`
- pred_norm: `(((prop_3 imply prop_6) until [0,832] prop_5) or ((prop_4 imply prop_1) and (prop_7 imply prop_2)))`

```diff
--- label_norm
+++ pred_norm
@@ -1,8 +1,8 @@
-((prop_3
+(((prop_3
 imply
-(prop_6
+prop_6)
 until
 [0,832]
-prop_5))
+prop_5)
 or
 ((prop_4
```

## Case 207

- user: `Transform the following sentence into Signal Temporal logic: Globally, while (prop_1), or (prop_3) then (prop_2).`
- label_norm: `globally ((prop_1 or prop_3) imply globally prop_2)`
- pred_norm: `globally ((prop_1 or prop_3) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-globally
 prop_2)
```

## Case 208

- user: `Transform the following sentence into Signal Temporal logic: If either the event (prop_2) or the transition action (prop_1) is detected, then all of the following conditions will be met: (prop_3).`
- label_norm: `globally ((prop_2 or prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 or prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 209

- user: `Transform the following sentence into Signal Temporal logic: Globally, if (prop_1), or (prop_2) then the following condition is true: (prop_3).`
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

## Case 210

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that everytime when (prop_2) or (prop_1), then in response (prop_3).`
- label_norm: `globally ((prop_2 or prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 or prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 211

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that when (prop_2), or (prop_1) then in response (prop_3).`
- label_norm: `globally ((prop_2 or prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 or prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 212

- user: `Transform the following sentence into Signal Temporal logic: You need to wait until (prop_2) before (prop_1).`
- label_norm: `(prop_2 until prop_1)`
- pred_norm: `(negation prop_2 until prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -1,3 +1,4 @@
-(prop_2
+(negation
+prop_2
 until
 prop_1)
```

## Case 213

- user: `Transform the following sentence into Signal Temporal logic: Globally, whenever (prop_2) and (prop_3), then all of the following conditions are true: (prop_1).`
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

## Case 214

- user: `Transform the following sentence into Signal Temporal logic: Globally, when (prop_3) or (prop_2) then all of the following conditions hold: (prop_1).`
- label_norm: `globally ((prop_3 or prop_2) imply finally prop_1)`
- pred_norm: `globally ((prop_3 or prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_1)
```

## Case 215

- user: `Transform the following sentence into Signal Temporal logic: Once (prop_1), (prop_2).`
- label_norm: `(finally prop_1 imply prop_2)`
- pred_norm: `(prop_1 imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,4 +1,3 @@
-(finally
-prop_1
+(prop_1
 imply
 prop_2)
```

## Case 216

- user: `Transform the following sentence into Signal Temporal logic: guarantee that you (prop_1) and (prop_2)`
- label_norm: `globally (prop_1 and prop_2)`
- pred_norm: `finally (prop_1 and prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,3 +1,3 @@
-globally
+finally
 (prop_1
 and
```

## Case 217

- user: `Transform the following sentence into Signal Temporal logic: Globally, while (prop_1) and (prop_3) then the following condition holds: (prop_2).`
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

## Case 218

- user: `Transform the following sentence into Signal Temporal logic: whenever (prop_1) or do not (prop_2)`
- label_norm: `finally (prop_1 or negation (finally prop_2))`
- pred_norm: `finally (prop_1 or negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -3,4 +3,3 @@
 or
 negation
-(finally
-prop_2))
+prop_2)
```

## Case 219

- user: `Transform the following sentence into Signal Temporal logic: don't (prop_1) or at any time (prop_2)`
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

## Case 220

- user: `Transform the following sentence into Signal Temporal logic: If (prop_6) happens, then keep (prop_5) to be true until (prop_2) in the next 300 time units, otherwise, if (prop_7) then (prop_1) and if (prop_4) then (prop_3).`
- label_norm: `((prop_6 imply (prop_5 until [0,300] prop_2)) or ((prop_7 imply prop_1) and (prop_4 imply prop_3)))`
- pred_norm: `(((prop_6 imply prop_5) until [0,300] prop_2) or ((prop_7 imply prop_1) and (prop_4 imply prop_3)))`

```diff
--- label_norm
+++ pred_norm
@@ -1,8 +1,8 @@
-((prop_6
+(((prop_6
 imply
-(prop_5
+prop_5)
 until
 [0,300]
-prop_2))
+prop_2)
 or
 ((prop_7
```

## Case 221

- user: `Transform the following sentence into Signal Temporal logic: You need to wait until (prop_2) before (prop_1).`
- label_norm: `(prop_2 until prop_1)`
- pred_norm: `(negation prop_2 until prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -1,3 +1,4 @@
-(prop_2
+(negation
+prop_2
 until
 prop_1)
```

## Case 222

- user: `Transform the following sentence into Signal Temporal logic: If (prop_6) happens, then keep (prop_1) to be true until (prop_2) in the next 300 time units, otherwise, if (prop_4) then (prop_5) and if (prop_3) then (prop_7).`
- label_norm: `((prop_6 imply (prop_1 until [0,300] prop_2)) or ((prop_4 imply prop_5) and (prop_3 imply prop_7)))`
- pred_norm: `(((prop_6 imply prop_1) until [0,300] prop_2) or ((prop_4 imply prop_5) and (prop_3 imply prop_7)))`

```diff
--- label_norm
+++ pred_norm
@@ -1,8 +1,8 @@
-((prop_6
+(((prop_6
 imply
-(prop_1
+prop_1)
 until
 [0,300]
-prop_2))
+prop_2)
 or
 ((prop_4
```

## Case 223

- user: `Transform the following sentence into Signal Temporal logic: Whenever (prop_3) or (prop_2) then all of the following conditions hold: (prop_1).`
- label_norm: `globally ((prop_3 or prop_2) imply finally prop_1)`
- pred_norm: `globally ((prop_3 or prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_1)
```

## Case 224

- user: `Transform the following sentence into Signal Temporal logic: Globally, in case that (prop_3), and (prop_2), then in response (prop_1).`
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

## Case 225

- user: `Transform the following sentence into Signal Temporal logic: Everytime when (prop_3), or (prop_2) then all of the following conditions hold: (prop_1).`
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

## Case 226

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that if (prop_3), and the scenario that (prop_1) doesn't occur, then in response there will eventually exist sometime in the future before the end of the execution, at which (prop_2).`
- label_norm: `globally ((prop_3 and prop_1) imply finally (globally prop_2))`
- pred_norm: `globally ((prop_3 and prop_1) imply finally prop_2)`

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

## Case 227

- user: `Transform the following sentence into Signal Temporal logic: Globally, in case that (prop_1) and (prop_2) then the following condition is true: (prop_3).`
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

## Case 228

- user: `Transform the following sentence into Signal Temporal logic: Everytime when (prop_2), or (prop_1), then (prop_3).`
- label_norm: `globally ((prop_2 or prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 or prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 229

- user: `Transform the following sentence into Signal Temporal logic: Globally, whenever the transition action that (prop_2) is detected or the scenario that (prop_1) is detected, then (prop_3).`
- label_norm: `globally ((prop_2 or prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 or prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 230

- user: `Transform the following sentence into Signal Temporal logic: In the case (prop_1), or (prop_3) then in response (prop_2).`
- label_norm: `globally ((prop_1 or prop_3) imply globally prop_2)`
- pred_norm: `globally ((prop_1 or prop_3) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-globally
 prop_2)
```

## Case 231

- user: `Transform the following sentence into Signal Temporal logic: at any time (prop_1) and don't (prop_2)`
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

## Case 232

- user: `Transform the following sentence into Signal Temporal logic: Globally, during the interval that (prop_3), and (prop_1), then (prop_2).`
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

## Case 233

- user: `Transform the following sentence into Signal Temporal logic: When (prop_1), and (prop_3) then (prop_2).`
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

## Case 234

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that whenever (prop_1) and (prop_2) then (prop_3).`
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

## Case 235

- user: `Transform the following sentence into Signal Temporal logic: During the interval that (prop_1) and (prop_3) then (prop_2).`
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

## Case 236

- user: `Transform the following sentence into Signal Temporal logic: (prop_2). Once (prop_1), (prop_3)`
- label_norm: `(prop_2 and (prop_1 until prop_3))`
- pred_norm: `(prop_2 and (prop_1 imply prop_3))`

```diff
--- label_norm
+++ pred_norm
@@ -2,4 +2,4 @@
 and
 (prop_1
-until
+imply
 prop_3))
```

## Case 237

- user: `Transform the following sentence into Signal Temporal logic: (prop_1) and then (prop_2).`
- label_norm: `(prop_1 imply prop_2)`
- pred_norm: `prop_1 until prop_2`

```diff
--- label_norm
+++ pred_norm
@@ -1,3 +1,3 @@
-(prop_1
-imply
-prop_2)
+prop_1
+until
+prop_2
```

## Case 238

- user: `Transform the following sentence into Signal Temporal logic: If (prop_2), and (prop_1), then the following condition holds: ultimately at a certain moment in the future before the simulation ends, (prop_3).`
- label_norm: `globally ((prop_2 and prop_1) imply finally prop_3)`
- pred_norm: `globally ((prop_2 and prop_1) imply finally (globally prop_3))`

```diff
--- label_norm
+++ pred_norm
@@ -5,3 +5,4 @@
 imply
 finally
-prop_3)
+(globally
+prop_3))
```

## Case 239

- user: `Transform the following sentence into Signal Temporal logic: If (prop_1) and (prop_3) then (prop_2).`
- label_norm: `((prop_1 and prop_3) imply prop_2)`
- pred_norm: `globally ((prop_1 and prop_3) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,2 +1,3 @@
+globally
 ((prop_1
 and
```

## Case 240

- user: `Transform the following sentence into Signal Temporal logic: While (prop_2) and (prop_1), then (prop_3).`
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

## Case 241

- user: `Transform the following sentence into Signal Temporal logic: don't (prop_1) and when possible (prop_2)`
- label_norm: `negation (prop_1 and finally prop_2)`
- pred_norm: `negation (finally prop_1 and finally prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,4 +1,5 @@
 negation
-(prop_1
+(finally
+prop_1
 and
 finally
```

## Case 242

- user: `Transform the following sentence into Signal Temporal logic: Globally, if (prop_1) then (prop_2).`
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

## Case 243

- user: `Transform the following sentence into Signal Temporal logic: do not (prop_1) and at any time (prop_2)`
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

## Case 244

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that everytime when (prop_2) or (prop_1), then in response (prop_3).`
- label_norm: `globally ((prop_2 or prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 or prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 245

- user: `Transform the following sentence into Signal Temporal logic: As soon as (prop_2), and (prop_3) then all of the following conditions are true: (prop_1).`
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

## Case 246

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that in case that (prop_3), or (prop_1) then all of the following conditions are true: (prop_2).`
- label_norm: `globally ((prop_3 or prop_1) imply globally prop_2)`
- pred_norm: `globally ((prop_3 or prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_2)
```

## Case 247

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that everytime when the transition action that (prop_3) and (prop_1), then all of the following conditions hold: (prop_2).`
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

## Case 248

- user: `Transform the following sentence into Signal Temporal logic: Globally, everytime when (prop_1), and (prop_3), then the following condition holds: eventually there will have to be a certain time instant in the future, at which (prop_2).`
- label_norm: `globally ((prop_1 and prop_3) imply finally (globally prop_2))`
- pred_norm: `globally ((prop_1 and prop_3) imply finally prop_2)`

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

## Case 249

- user: `Transform the following sentence into Signal Temporal logic: Globally, during the interval that (prop_3), and (prop_1), then (prop_2).`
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

## Case 250

- user: `Transform the following sentence into Signal Temporal logic: at some time (prop_1) or don't (prop_2)`
- label_norm: `finally (prop_1 or negation (finally prop_2))`
- pred_norm: `finally (prop_1 or negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -3,4 +3,3 @@
 or
 negation
-(finally
-prop_2))
+prop_2)
```

## Case 251

- user: `Transform the following sentence into Signal Temporal logic: (prop_2). Once (prop_1), (prop_3)`
- label_norm: `(prop_2 and (prop_1 until prop_3))`
- pred_norm: `(prop_2 and (prop_1 imply prop_3))`

```diff
--- label_norm
+++ pred_norm
@@ -2,4 +2,4 @@
 and
 (prop_1
-until
+imply
 prop_3))
```

## Case 252

- user: `Transform the following sentence into Signal Temporal logic: If (prop_2), or the event that (prop_1) gets detected, then all of the following conditions are true: (prop_3).`
- label_norm: `globally ((prop_2 or prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 or prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 253

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that while (prop_1) and (prop_2), then the following condition is true: (prop_3).`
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

## Case 254

- user: `Transform the following sentence into Signal Temporal logic: While (prop_1), and (prop_2) then all of the following conditions are true: finally there will have to be a certain time point in the future before the simulation ends, at which (prop_3).`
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

## Case 255

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that when (prop_1), or (prop_3) then the following condition is true: there will be sometime in the future before the execution ends, at which (prop_2).`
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

## Case 256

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

## Case 257

- user: `Transform the following sentence into Signal Temporal logic: Globally, if (prop_3), and (prop_1), then (prop_2).`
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

## Case 258

- user: `Transform the following sentence into Signal Temporal logic: Whenever (prop_1) or (prop_2) then all of the following conditions hold: (prop_3).`
- label_norm: `globally ((prop_1 or prop_2) imply finally prop_3)`
- pred_norm: `globally ((prop_1 or prop_2) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_3)
```

## Case 259

- user: `Transform the following sentence into Signal Temporal logic: Globally, whenever the scenario that (prop_2) does not take place and (prop_1), then the following condition is true: (prop_3).`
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

## Case 260

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that in case that (prop_2), and (prop_3) then in response (prop_1).`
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

## Case 261

- user: `Transform the following sentence into Signal Temporal logic: Everytime when (prop_2) and the scenario that (prop_3) does not get observed, then the following condition is true: (prop_1).`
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

## Case 262

- user: `Transform the following sentence into Signal Temporal logic: You need to wait until (prop_2) before (prop_1).`
- label_norm: `(prop_2 until prop_1)`
- pred_norm: `(negation prop_2 until prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -1,3 +1,4 @@
-(prop_2
+(negation
+prop_2
 until
 prop_1)
```

## Case 263

- user: `Transform the following sentence into Signal Temporal logic: When (prop_1), then the following condition is true: (prop_2).`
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

## Case 264

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that everytime when (prop_3) or (prop_2), then the following condition is true: (prop_1).`
- label_norm: `globally ((prop_3 or prop_2) imply finally prop_1)`
- pred_norm: `globally ((prop_3 or prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_1)
```

## Case 265

- user: `Transform the following sentence into Signal Temporal logic: In case that (prop_1) and (prop_2) then all of the following conditions hold: (prop_3).`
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

## Case 266

- user: `Transform the following sentence into Signal Temporal logic: (prop_1). Once (prop_2), (prop_3)`
- label_norm: `(prop_1 and (prop_2 imply prop_3))`
- pred_norm: `(prop_1 and (prop_2 until prop_3))`

```diff
--- label_norm
+++ pred_norm
@@ -2,4 +2,4 @@
 and
 (prop_2
-imply
+until
 prop_3))
```

## Case 267

- user: `Transform the following sentence into Signal Temporal logic: don't (prop_1) and at any time (prop_2)`
- label_norm: `negation (prop_1 and finally prop_2)`
- pred_norm: `negation (finally prop_1 and finally prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,4 +1,5 @@
 negation
-(prop_1
+(finally
+prop_1
 and
 finally
```

## Case 268

- user: `Transform the following sentence into Signal Temporal logic: In case that (prop_3), and the transition action that (prop_2) is detected, then the following condition holds: (prop_1).`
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

## Case 269

- user: `Transform the following sentence into Signal Temporal logic: (prop_1) or don't (prop_2)`
- label_norm: `(prop_1 or negation (finally prop_2))`
- pred_norm: `(prop_1 or negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -2,4 +2,3 @@
 or
 negation
-(finally
-prop_2))
+prop_2)
```

## Case 270

- user: `Transform the following sentence into Signal Temporal logic: Globally, whenever (prop_1) and (prop_3), then all of the following conditions are true: (prop_2).`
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

## Case 271

- user: `Transform the following sentence into Signal Temporal logic: when possible (prop_1) or don't (prop_2)`
- label_norm: `finally (prop_1 or negation (finally prop_2))`
- pred_norm: `finally (prop_1 or negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -3,4 +3,3 @@
 or
 negation
-(finally
-prop_2))
+prop_2)
```

## Case 272

- user: `Transform the following sentence into Signal Temporal logic: In the event that (prop_3), and (prop_1), then in response (prop_2).`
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

## Case 273

- user: `Transform the following sentence into Signal Temporal logic: Globally, if (prop_1), and (prop_2) then all of the following conditions are true: (prop_3).`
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

## Case 274

- user: `Transform the following sentence into Signal Temporal logic: Globally, while (prop_2), or (prop_3), then all of the following conditions are true: (prop_1).`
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

## Case 275

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that whenever (prop_2) and (prop_1) then (prop_3).`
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

## Case 276

- user: `Transform the following sentence into Signal Temporal logic: When (prop_3) or the transition action that (prop_2) gets detected then all of the following conditions hold: (prop_1).`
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

## Case 277

- user: `Transform the following sentence into Signal Temporal logic: If (prop_5) happens, then keep (prop_7) to be true until (prop_6) in the next 3541 time units, otherwise, if (prop_1) then (prop_2) and if (prop_4) then (prop_3).`
- label_norm: `((prop_5 imply (prop_7 until [0,3541] prop_6)) or ((prop_1 imply prop_2) and (prop_4 imply prop_3)))`
- pred_norm: `(((prop_5 imply prop_7) until [0,3541] prop_6) or ((prop_1 imply prop_2) and (prop_4 imply prop_3)))`

```diff
--- label_norm
+++ pred_norm
@@ -1,8 +1,8 @@
-((prop_5
+(((prop_5
 imply
-(prop_7
+prop_7)
 until
 [0,3541]
-prop_6))
+prop_6)
 or
 ((prop_1
```

## Case 278

- user: `Transform the following sentence into Signal Temporal logic: If (prop_2) and (prop_1), then (prop_3).`
- label_norm: `((prop_2 and prop_1) imply prop_3)`
- pred_norm: `globally ((prop_2 and prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -1,2 +1,3 @@
+globally
 ((prop_2
 and
```

## Case 279

- user: `Transform the following sentence into Signal Temporal logic: Everytime when (prop_2), or (prop_1), then (prop_3).`
- label_norm: `globally ((prop_2 or prop_1) imply globally prop_3)`
- pred_norm: `globally ((prop_2 or prop_1) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_3)
```

## Case 280

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that whenever (prop_3) and (prop_2), then the following condition holds: (prop_1).`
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

## Case 281

- user: `Transform the following sentence into Signal Temporal logic: Globally, while (prop_2) and (prop_1) then the following condition is true: (prop_3).`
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

## Case 282

- user: `Transform the following sentence into Signal Temporal logic: In the case (prop_3), and (prop_2) then all of the following conditions hold: (prop_1).`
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

## Case 283

- user: `Transform the following sentence into Signal Temporal logic: Globally, in case that (prop_1), and (prop_3) then all of the following conditions hold: there needs to exist a time within 1935 to 3678 time units, at which (prop_2).`
- label_norm: `globally ((prop_1 and prop_3) imply finally [1935,3678] (globally prop_2))`
- pred_norm: `globally ((prop_1 and prop_3) imply finally [1935,3678] prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -6,4 +6,3 @@
 finally
 [1935,3678]
-(globally
-prop_2))
+prop_2)
```

## Case 284

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that in case that (prop_3) or (prop_1) then (prop_2).`
- label_norm: `globally ((prop_3 or prop_1) imply globally prop_2)`
- pred_norm: `globally ((prop_3 or prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_2)
```

## Case 285

- user: `Transform the following sentence into Signal Temporal logic: Globally, everytime when the event that (prop_3) occurs and (prop_2) then the following condition holds: there needs to ultimately exist a certain time instant in the future before the execution ends, at which (prop_1).`
- label_norm: `globally ((prop_3 and prop_2) imply finally (globally prop_1))`
- pred_norm: `globally ((prop_3 and prop_2) imply finally prop_1)`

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

## Case 286

- user: `Transform the following sentence into Signal Temporal logic: Globally, if (prop_3), and (prop_2) then the following condition is true: continuously (prop_1).`
- label_norm: `globally ((prop_3 and prop_2) imply prop_1)`
- pred_norm: `globally ((prop_3 and prop_2) imply globally prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,3 +4,4 @@
 prop_2)
 imply
+globally
 prop_1)
```

## Case 287

- user: `Transform the following sentence into Signal Temporal logic: Guarantee to (prop_1)`
- label_norm: `finally prop_1`
- pred_norm: `globally prop_1`

```diff
--- label_norm
+++ pred_norm
@@ -1,2 +1,2 @@
-finally
+globally
 prop_1
```

## Case 288

- user: `Transform the following sentence into Signal Temporal logic: The following condition is true every time (prop_1) happens: eventually (prop_2) will happen within 756 to 5532 time units.`
- label_norm: `globally (prop_1 imply globally [36,57] (finally [756,5532] prop_2))`
- pred_norm: `globally (prop_1 imply globally [756,5532] (finally prop_2))`

```diff
--- label_norm
+++ pred_norm
@@ -3,6 +3,5 @@
 imply
 globally
-[36,57]
+[756,5532]
 (finally
-[756,5532]
 prop_2))
```

## Case 289

- user: `Transform the following sentence into Signal Temporal logic: Globally, whenever (prop_1) or (prop_3), then all of the following conditions are true: (prop_2).`
- label_norm: `globally ((prop_1 or prop_3) imply globally prop_2)`
- pred_norm: `globally ((prop_1 or prop_3) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-globally
 prop_2)
```

## Case 290

- user: `Transform the following sentence into Signal Temporal logic: Globally, during the interval that (prop_1) or the event that (prop_2) doesn't get observed, then all of the following conditions are true: (prop_3).`
- label_norm: `globally ((prop_1 or prop_2) imply finally prop_3)`
- pred_norm: `globally ((prop_1 or prop_2) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_3)
```

## Case 291

- user: `Transform the following sentence into Signal Temporal logic: If (prop_2) is observed, keep it until (prop_1), but do not do (prop_3).`
- label_norm: `((prop_2 until prop_1) or negation prop_3)`
- pred_norm: `((prop_2 until prop_1) and negation prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -2,5 +2,5 @@
 until
 prop_1)
-or
+and
 negation
 prop_3)
```

## Case 292

- user: `Transform the following sentence into Signal Temporal logic: When (prop_3) or the event that (prop_2) gets detected, then the following condition holds: (prop_1).`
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

## Case 293

- user: `Transform the following sentence into Signal Temporal logic: As soon as (prop_1) or (prop_2) then finally there has to exist a certain moment in the future before the simulation ends, at which (prop_3).`
- label_norm: `globally ((prop_1 or prop_2) imply finally (globally prop_3))`
- pred_norm: `globally ((prop_1 or prop_2) imply finally prop_3)`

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

## Case 294

- user: `Transform the following sentence into Signal Temporal logic: Globally, while (prop_1), or (prop_3), then all of the following conditions are true: (prop_2).`
- label_norm: `globally ((prop_1 or prop_3) imply globally prop_2)`
- pred_norm: `globally ((prop_1 or prop_3) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_3)
 imply
-globally
 prop_2)
```

## Case 295

- user: `Transform the following sentence into Signal Temporal logic: (prop_1) until don't (prop_2)`
- label_norm: `(prop_1 until negation (finally prop_2))`
- pred_norm: `(prop_1 until negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -2,4 +2,3 @@
 until
 negation
-(finally
-prop_2))
+prop_2)
```

## Case 296

- user: `Transform the following sentence into Signal Temporal logic: (prop_2). Once (prop_3), (prop_1)`
- label_norm: `(prop_2 and (prop_3 until prop_1))`
- pred_norm: `(prop_2 and (prop_3 imply prop_1))`

```diff
--- label_norm
+++ pred_norm
@@ -2,4 +2,4 @@
 and
 (prop_3
-until
+imply
 prop_1))
```

## Case 297

- user: `Transform the following sentence into Signal Temporal logic: do not (prop_1) and repeatedly (prop_2)`
- label_norm: `negation (finally prop_1 and globally (finally prop_2))`
- pred_norm: `negation (prop_1 and globally (finally prop_2))`

```diff
--- label_norm
+++ pred_norm
@@ -1,5 +1,4 @@
 negation
-(finally
-prop_1
+(prop_1
 and
 globally
```

## Case 298

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that if (prop_1), then all of the following conditions hold: at a certain time point in the future before the simulation ends (prop_2).`
- label_norm: `globally (prop_1 imply finally (globally prop_2))`
- pred_norm: `globally (prop_1 imply finally prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -3,4 +3,3 @@
 imply
 finally
-(globally
-prop_2))
+prop_2)
```

## Case 299

- user: `Transform the following sentence into Signal Temporal logic: When (prop_3) or the transition action that (prop_1) gets detected then all of the following conditions hold: (prop_2).`
- label_norm: `globally ((prop_3 or prop_1) imply globally prop_2)`
- pred_norm: `globally ((prop_3 or prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_2)
```

## Case 300

- user: `Transform the following sentence into Signal Temporal logic: In case that the scenario that (prop_3) gets observed or the scenario that (prop_1) occurs then all of the following conditions hold: (prop_2).`
- label_norm: `globally ((prop_3 or prop_1) imply globally prop_2)`
- pred_norm: `globally ((prop_3 or prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-globally
 prop_2)
```

## Case 301

- user: `Transform the following sentence into Signal Temporal logic: When (prop_2) or the transition action that (prop_3) gets detected then all of the following conditions hold: (prop_1).`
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

## Case 302

- user: `Transform the following sentence into Signal Temporal logic: During the interval that (prop_3), or (prop_2) then (prop_1).`
- label_norm: `globally ((prop_3 or prop_2) imply finally prop_1)`
- pred_norm: `globally ((prop_3 or prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_1)
```

## Case 303

- user: `Transform the following sentence into Signal Temporal logic: when possible (prop_1) or don't (prop_2)`
- label_norm: `finally (prop_1 or negation (finally prop_2))`
- pred_norm: `finally (prop_1 or negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -3,4 +3,3 @@
 or
 negation
-(finally
-prop_2))
+prop_2)
```

## Case 304

- user: `Transform the following sentence into Signal Temporal logic: Globally, in case that the scenario that (prop_3) is detected, and (prop_1) then in response (prop_2).`
- label_norm: `globally ((prop_3 and prop_1) imply finally prop_2)`
- pred_norm: `globally ((prop_3 and prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-finally
 prop_2)
```

## Case 305

- user: `Transform the following sentence into Signal Temporal logic: If (prop_5) happens, then keep (prop_4) to be true until (prop_2) in the next 6082 time units, otherwise, if (prop_1) then (prop_3) and if (prop_7) then (prop_6).`
- label_norm: `((prop_5 imply (prop_4 until [0,6082] prop_2)) or ((prop_1 imply prop_3) and (prop_7 imply prop_6)))`
- pred_norm: `(((prop_5 imply prop_4) until [0,6082] prop_2) or ((prop_1 imply prop_3) and (prop_7 imply prop_6)))`

```diff
--- label_norm
+++ pred_norm
@@ -1,8 +1,8 @@
-((prop_5
+(((prop_5
 imply
-(prop_4
+prop_4)
 until
 [0,6082]
-prop_2))
+prop_2)
 or
 ((prop_1
```

## Case 306

- user: `Transform the following sentence into Signal Temporal logic: Either always ensure that (prop_1) happens whenever (prop_2) occurs, or else make sure that (prop_3) finally happens.`
- label_norm: `((prop_1 imply prop_2) or finally prop_3)`
- pred_norm: `((prop_2 imply prop_1) or finally prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -1,5 +1,5 @@
-((prop_1
+((prop_2
 imply
-prop_2)
+prop_1)
 or
 finally
```

## Case 307

- user: `Transform the following sentence into Signal Temporal logic: Globally, while (prop_3) or (prop_2) then the following condition holds: (prop_1).`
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

## Case 308

- user: `Transform the following sentence into Signal Temporal logic: While (prop_2) and (prop_3) are happening, the scenario (prop_1) should be observed within the next 8345 to 16272 time units.`
- label_norm: `globally ((prop_2 and prop_3) imply finally [8345,16272] prop_1)`
- pred_norm: `globally ((prop_2 and prop_3) imply globally [8345,16272] prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,5 +4,5 @@
 prop_3)
 imply
-finally
+globally
 [8345,16272]
 prop_1)
```

## Case 309

- user: `Transform the following sentence into Signal Temporal logic: In case that (prop_3), and the transition action that (prop_2) is detected, then the following condition holds: (prop_1).`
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

## Case 310

- user: `Transform the following sentence into Signal Temporal logic: If (prop_3) is not the case, then (prop_1) should occur until (prop_2).`
- label_norm: `(negation prop_3 or (prop_1 until prop_2))`
- pred_norm: `(negation prop_3 imply (prop_1 until prop_2))`

```diff
--- label_norm
+++ pred_norm
@@ -1,5 +1,5 @@
 (negation
 prop_3
-or
+imply
 (prop_1
 until
```

## Case 311

- user: `Transform the following sentence into Signal Temporal logic: If (prop_6) happens, then keep (prop_5) to be true until (prop_2) in the next 7812 time units, otherwise, if (prop_7) then (prop_1) and if (prop_4) then (prop_3).`
- label_norm: `((prop_6 imply (prop_5 until [0,7812] prop_2)) or ((prop_7 imply prop_1) and (prop_4 imply prop_3)))`
- pred_norm: `(((prop_6 imply prop_5) until [0,7812] prop_2) or ((prop_7 imply prop_1) and (prop_4 imply prop_3)))`

```diff
--- label_norm
+++ pred_norm
@@ -1,8 +1,8 @@
-((prop_6
+(((prop_6
 imply
-(prop_5
+prop_5)
 until
 [0,7812]
-prop_2))
+prop_2)
 or
 ((prop_7
```

## Case 312

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that whenever (prop_1), and (prop_2), then in response (prop_3).`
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

## Case 313

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that when (prop_1), and (prop_2), (prop_3).`
- label_norm: `globally ((prop_1 and prop_2) imply finally (globally prop_3))`
- pred_norm: `globally ((prop_1 and prop_2) imply globally (finally prop_3))`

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
 prop_3))
```

## Case 314

- user: `Transform the following sentence into Signal Temporal logic: While (prop_2) and (prop_3) are happening, the scenario (prop_1) should be observed within the next 6414 to 15658 time units.`
- label_norm: `globally ((prop_2 and prop_3) imply finally [6414,15658] prop_1)`
- pred_norm: `globally ((prop_2 and prop_3) imply globally [6414,15658] prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,5 +4,5 @@
 prop_3)
 imply
-finally
+globally
 [6414,15658]
 prop_1)
```

## Case 315

- user: `Transform the following sentence into Signal Temporal logic: Globally, if (prop_2), and (prop_1), then all of the following conditions hold: there is a certain moment in the future before the end of the execution, at which (prop_3).`
- label_norm: `globally ((prop_2 and prop_1) imply finally (globally prop_3))`
- pred_norm: `globally ((prop_2 and prop_1) imply finally prop_3)`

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

## Case 316

- user: `Transform the following sentence into Signal Temporal logic: When (prop_2), and (prop_3) then (prop_1).`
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

## Case 317

- user: `Transform the following sentence into Signal Temporal logic: While (prop_2) and (prop_3) then the following condition holds: (prop_1).`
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

## Case 318

- user: `Transform the following sentence into Signal Temporal logic: While (prop_1) and (prop_3), then (prop_2).`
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

## Case 319

- user: `Transform the following sentence into Signal Temporal logic: In case that (prop_1) or (prop_2), then all of the following conditions hold: (prop_3).`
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

## Case 320

- user: `Transform the following sentence into Signal Temporal logic: During the interval that (prop_3) and (prop_2) then (prop_1).`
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

## Case 321

- user: `Transform the following sentence into Signal Temporal logic: While (prop_1) and (prop_3) are happening, the scenario (prop_2) should be observed within the next 4042 to 11486 time units.`
- label_norm: `globally ((prop_1 and prop_3) imply finally [4042,11486] prop_2)`
- pred_norm: `globally ((prop_1 and prop_3) imply globally [4042,11486] prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,5 +4,5 @@
 prop_3)
 imply
-finally
+globally
 [4042,11486]
 prop_2)
```

## Case 322

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that in case that (prop_1) and (prop_2), then the following condition holds: (prop_3).`
- label_norm: `globally ((prop_1 and prop_2) imply finally prop_3)`
- pred_norm: `globally ((prop_1 and prop_2) imply prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_3)
```

## Case 323

- user: `Transform the following sentence into Signal Temporal logic: In the case (prop_1), and (prop_2) then in response at a certain moment within the subsequent 1 to 2 time units (prop_3).`
- label_norm: `globally ((prop_1 and prop_2) imply finally [1,2] (globally prop_3))`
- pred_norm: `globally ((prop_1 and prop_2) imply finally [1,2] prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -6,4 +6,3 @@
 finally
 [1,2]
-(globally
-prop_3))
+prop_3)
```

## Case 324

- user: `Transform the following sentence into Signal Temporal logic: During the interval that the event that (prop_1) does not get detected, and (prop_2), then all of the following conditions are true: (prop_3).`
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

## Case 325

- user: `Transform the following sentence into Signal Temporal logic: While (prop_1) and (prop_2) then the following condition holds: (prop_3).`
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

## Case 326

- user: `Transform the following sentence into Signal Temporal logic: When (prop_3), and (prop_1) then the following condition is true: (prop_2).`
- label_norm: `globally ((prop_3 and prop_1) imply finally prop_2)`
- pred_norm: `globally ((prop_3 and prop_1) imply prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_1)
 imply
-finally
 prop_2)
```

## Case 327

- user: `Transform the following sentence into Signal Temporal logic: Globally, everytime when (prop_1), and the transition action that (prop_2) occurs then all of the following conditions hold: (prop_3).`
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

## Case 328

- user: `Transform the following sentence into Signal Temporal logic: It is always the case that in case that (prop_2) and (prop_1), then in response (prop_3).`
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

## Case 329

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

## Case 330

- user: `Transform the following sentence into Signal Temporal logic: (prop_1) and don't (prop_2)`
- label_norm: `(prop_1 and negation (finally prop_2))`
- pred_norm: `(prop_1 and negation prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -2,4 +2,3 @@
 and
 negation
-(finally
-prop_2))
+prop_2)
```

## Case 331

- user: `Transform the following sentence into Signal Temporal logic: Globally, if (prop_3), and (prop_2) then all of the following conditions are true: (prop_1).`
- label_norm: `globally ((prop_3 and prop_2) imply finally prop_1)`
- pred_norm: `globally ((prop_3 and prop_2) imply prop_1)`

```diff
--- label_norm
+++ pred_norm
@@ -4,4 +4,3 @@
 prop_2)
 imply
-finally
 prop_1)
```

## Case 332

- user: `Transform the following sentence into Signal Temporal logic: Until (prop_2) happens and (prop_3) is true as a result, make sure that both (prop_1) and (prop_4) are true.`
- label_norm: `((prop_1 and prop_4) until (prop_2 imply prop_3))`
- pred_norm: `((prop_2 and prop_3) until (prop_1 imply prop_4))`

```diff
--- label_norm
+++ pred_norm
@@ -1,7 +1,7 @@
-((prop_1
+((prop_2
 and
-prop_4)
+prop_3)
 until
-(prop_2
+(prop_1
 imply
-prop_3))
+prop_4))
```

## Case 333

- user: `Transform the following sentence into Signal Temporal logic: Until at some point during 418 to infinity time steps, make sure that (prop_1) does not happen and at the same time (prop_2) and (prop_3) happen.`
- label_norm: `((prop_2 and prop_3) until [418,infinite] negation prop_1)`
- pred_norm: `(negation prop_1 until [418,infinite] (prop_2 and prop_3))`

```diff
--- label_norm
+++ pred_norm
@@ -1,7 +1,7 @@
-((prop_2
-and
-prop_3)
+(negation
+prop_1
 until
 [418,infinite]
-negation
-prop_1)
+(prop_2
+and
+prop_3))
```

## Case 334

- user: `Transform the following sentence into Signal Temporal logic: Either the case that (prop_1) happens is not equivalent to the case that (prop_3) does not happen, or from 475 time units onwards, (prop_2) should always be true.`
- label_norm: `((negation (prop_3) equal prop_1) or globally [475,infinite] prop_2)`
- pred_norm: `((negation (prop_1 equal prop_3) or globally [475,infinite] prop_2)`

```diff
--- label_norm
+++ pred_norm
@@ -1,6 +1,6 @@
 ((negation
-(prop_3)
+(prop_1
 equal
-prop_1)
+prop_3)
 or
 globally
```

## Case 335

- user: `Transform the following sentence into Signal Temporal logic: If (prop_2) and (prop_1) happen at the same time, then for each time instant in the next 58 to 386 time units, (prop_3) should be true.`
- label_norm: `((prop_2 and prop_1) equal globally [58,386] prop_3)`
- pred_norm: `((prop_2 and prop_1) imply globally [58,386] prop_3)`

```diff
--- label_norm
+++ pred_norm
@@ -2,5 +2,5 @@
 and
 prop_1)
-equal
+imply
 globally
 [58,386]
```

