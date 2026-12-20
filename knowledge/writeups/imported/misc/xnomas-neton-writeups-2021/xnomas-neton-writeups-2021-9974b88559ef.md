# MathTomata

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B85BD031B5C64F8F`
> Repository: xnomas/NetOn-Writeups-2021
> Original path: MathTomata/README.md
> Source: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/MathTomata/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This is where good ol' Google comes in. I Googled (duckducked actually) DFA wikipedia, and yeah, wikipedia is not considered the best resource by everyone. But to me it's the first thing that springs to mind. SO here. Looking at the example notation, this challenge is obviously a Deterministic Finite Automaton for which the following is true: This is a graphical representation of the following automaton: The first transition is in red where S0 maps to itself thanks to the 0. Then a 1 is sent, this maps from S0 to S1, and finally a 1 is sent which maps S1 to S0 (yellow). The long winded explenation is over, on to the solution.

## Concept

This is where good ol' Google comes in. I Googled (duckducked actually) DFA wikipedia, and yeah, wikipedia is not considered the best resource by everyone. But to me it's the first thing that springs to mind. SO here. Looking at the example notation, this challenge is obviously a Deterministic Finite Automaton for which the following is true: This is a graphical representation of the following automaton: The first transition is in red where S0 maps to itself thanks to the 0. Then a 1 is sent, this maps from S0 to S1, and finally a 1 is sent which maps S1 to S0 (yellow). The long winded explenation is over, on to the solution.

## Objective

Reproduce the documented solution for MathTomata and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What is DFA?
- What is DFA? (command 2)
- Solution

## Phases

### analysis: What is DFA?

This is where good ol' Google comes in. I Googled (duckducked actually) DFA wikipedia, and yeah, wikipedia is not considered the best resource by everyone. But to me it's the first thing that springs to mind. SO here. Looking at the example notation, this challenge is obviously a Deterministic Finite Automaton for which the following is true: This is a graphical representation of the following automaton: The first transition is in red where S0 maps to itself thanks to the 0. Then a 1 is sent, th

Documented artifact:
Q = {Q0,Q1,Q2,Q3,Q4,Q5,Q6,Q7,Q8,Q9}; Q is a finite set of states that the automaton has

Σ = {d,m,n,p,s,t,0,1,3}; Σ is the alphabet for our automaton 

δ = f; δ is the transition function 

q0 = Q0; q0 is the start state 

F = Q9; accept state

f(Q0,t)=Q1; f(Q1,3)=Q2; f(Q2,d)=Q3; f(Q3,p)=Q4; f(Q3,m)=Q8; f(Q4,0)=Q5; f(Q5,1)=Q6; f(Q5,n)=Q7; f(Q6,s)=Q4; f(Q7,3)=Q2; f(Q8,3)=Q9;

^ And this essentially a transition table, we know what a certain input to a given state will lead to.

### analysis: What is DFA? (command 2)

This is where good ol' Google comes in. I Googled (duckducked actually) DFA wikipedia, and yeah, wikipedia is not considered the best resource by everyone. But to me it's the first thing that springs to mind. SO here. Looking at the example notation, this challenge is obviously a Deterministic Finite Automaton for which the following is true: This is a graphical representation of the following automaton: The first transition is in red where S0 maps to itself thanks to the 0. Then a 1 is sent, th

```java
Q = {S0,S1,S2}

Σ = {0,1}

δ = f

q0 = S0

Transition table:
+---------------------------+
|f(S0,0) = S0 | f(S0,1) = S1|
|---------------------------|
|f(S1,0) = S1 | f(S1,1) = S0|
|---------------------------|
|f(S2,0) = S1 | f(S2,1) = S2|
+---------------------------+
```

### exploitation: Solution

So here is the (very poorly made) graphical representation of our DFA. Just to refresh your memory, here is the formal representation: Trying to take a direct route straight to Q9 gives us t3dp0n3dm3, but doesn't this seem incosistent with our hint at the start? Ada was poisoned and like this we left out 1s! So here is the final transition: Here red lines are the through transition on the line and yellow is a second transition. So what do we get now? t3dp01s0n3dm3. FLAG:<REDACTED_FLAG>

```java
Q = {Q0,Q1,Q2,Q3,Q4,Q5,Q6,Q7,Q8,Q9}

Σ = {d,m,n,p,s,t,0,1,3}

q0 = Q0

F = Q9

δ = f

f(Q0,t)=Q1; f(Q1,3)=Q2; f(Q2,d)=Q3; f(Q3,p)=Q4; f(Q3,m)=Q8; f(Q4,0)=Q5; f(Q5,1)=Q6; f(Q5,n)=Q7; f(Q6,s)=Q4; f(Q7,3)=Q2; f(Q8,3)=Q9;
```

## Source

- Repository: `xnomas/NetOn-Writeups-2021`
- Path: `MathTomata/README.md`
- Commit: `705698f7cd29dcca0bf8d37e8904754aac31d461`
- URL: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/MathTomata/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
