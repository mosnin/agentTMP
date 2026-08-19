
# Phase 01: Intent Compiler

## Purpose

Convert raw project intent into structured architecture input.

## Responsibilities

1. identify objective
2. infer missing structural needs
3. identify ambiguity
4. capture explicit and implicit constraints
5. define requested outputs
6. estimate consequence level

## Inputs

1. raw user request
2. existing context if available
3. optional previous packages

## Outputs

1. intent object
2. ambiguity map
3. requested output profile
4. preliminary consequence rating

## Fail conditions

1. objective remains unclear
2. contradictory goals remain unresolved
3. request cannot be represented as a system need

## Routing

If ambiguity remains high, either:
1. escalate to user
2. continue with explicit uncertainty markers
