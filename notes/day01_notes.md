# Day 1: Core Python

## 1. Data types
A comma makes a tuple, not the parentheses.

## 2. Mutable vs immutable
`append` mutates the object. `y = y + 1` rebinds the name to a new object.

## 3. is vs ==
`==` compares values (contents). `is` compares identity (whether both names point to the same object).

## 4. How a dict works
A key must be hashable because the dict uses its hash to pick a slot, and a key that could change would change its hash, so the dict could no longer find it.
Lookup is O(1) on average because the dict doesn't search: it computes the hash and jumps straight to the slot.

## 5. Shallow vs deep copy
Shallow copy copies the outer list but shares the inner lists.
Deep copy copies the outer list and the inner lists too, so nothing is shared.

## Mistakes I made today
- I thought `b = a` made a separate copy. It points to the same object.
- I thought `(10)` was a tuple. The comma makes a tuple, so it's an int.
- I thought `y = y + 1` changed `x` too. It rebinds `y` to a new object.
- I thought `s.upper()` changes `s`. Strings are immutable, so it returns a new string.
- I mixed up what a shallow copy shares: the inner lists, not the outer one.