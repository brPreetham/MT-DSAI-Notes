---
{"dg-publish":true,"permalink":"/notes/slicing-in-python/","tags":["#MTech","#DSAI","#PDS"],"created":"2026-12-29T16:26:04.072+05:30","updated":"2026-12-29T16:26:04.073+05:30","dg-note-properties":{"Semester":["Sem 1"],"Subject":["PDS"],"Session":["Session 01"],"Module":["04.Data Types"],"SubModule":["03.Dataype Operations"],"Status":["Done"],"DueDate":null,"tags":["#MTech","#DSAI","#PDS"],"aliases":["Slicing"],"jupyter":{"jupytext":{"cell_metadata_filter":"-all","formats":"ipynb,md","text_representation":{"extension":".md","format_name":"markdown","format_version":"1.3","jupytext_version":"1.19.6"}},"kernelspec":{"display_name":"Python 3 (ipykernel)","language":"python","name":"python3"}}}}
---

# Abstract

> [!ABST] Slicing in Python
> is technique to extract a sepecific subset of elements from an ordered, indexible collection.
>  


# Breakdown

## Summary of slicing operations

All examples below use `s = [0, 1, 2, 3, 4, 5]`.

| Operation                 | Syntax                     | Example             | Output               | Behavior                                                               |
| ------------------------- | -------------------------- | ------------------- | -------------------- | ---------------------------------------------------------------------- |
| **Basic range**           | `s[start:stop]`            | `s[1:4]`            | `[1, 2, 3]`          | Extracts from `start` up to `stop - 1`.                                |
| **From beginning**        | `s[:stop]`                 | `s[:3]`             | `[0, 1, 2]`          | Omits `start`, defaulting to index `0`.                                |
| **To end**                | `s[start:]`                | `s[3:]`             | `[3, 4, 5]`          | Omits `stop`, defaulting to the end of the sequence.                   |
| **Shallow copy**          | `s[:]`                     | `s[:]`              | `[0, 1, 2, 3, 4, 5]` | Copies the entire sequence into a new object.                          |
| **Step / stride**         | `s[start:stop:step]`       | `s[0:5:2]`          | `[0, 2, 4]`          | Skips elements by `step` amount.                                       |
| **Every _n_-th item**     | `s[::step]`                | `s[::2]`            | `[0, 2, 4]`          | Selects every `step`-th item across the whole sequence.                |
| **Negative indices**      | `s[-start:-stop]`          | `s[-4:-1]`          | `[2, 3, 4]`          | Counts backward from the end (`-1` is the last item).                  |
| **Last _n_ items**        | `s[-n:]`                   | `s[-2:]`            | `[4, 5]`             | Gets the final `n` elements.                                           |
| **Exclude last _n_**      | `s[:-n]`                   | `s[:-2]`            | `[0, 1, 2, 3]`       | Gets everything except the final `n` elements.                         |
| **Reverse sequence**      | `s[::-1]`                  | `s[::-1]`           | `[5, 4, 3, 2, 1, 0]` | Traverses backward from end to start.                                  |
| **Reverse range**         | `s[start:stop:-1]`         | `s[4:1:-1]`         | `[4, 3, 2]`          | Slices backward (`start` must be greater than `stop`).                 |
| **Out-of-bounds**         | `s[:100]`                  | `s[:100]`           | `[0, 1, 2, 3, 4, 5]` | Safely clamps to the sequence boundaries without raising `IndexError`. |
| **Slice assignment**      | `s[start:stop] = iterable` | `s[1:3] = [9, 8]`   | `[0, 9, 8, 3, 4, 5]` | Replaces, inserts, or resizes items in-place (mutable sequences only). |
| **Slice deletion**        | `del s[start:stop]`        | `del s[1:4]`        | `[0, 4, 5]`          | Removes a range of items in-place (mutable sequences only).            |
| **Reusable slice object** | `slice(start, stop, step)` | `s[slice(1, 5, 2)]` | `[1, 3]`             | Stores slice parameters in a variable for reuse across sequences.      |
# Case Studies

```python
string1="0123456789"

print(string1[5]) ## indexing single element
print(string1[-3]) ## Negative indexing refers to 5th element from end.
print(string1[:5]) ## Omitting first -> 0
print(string1[2:7][2]) ## indexing after slicing
print(string1[2:10:1])  ## Every item from 2nd to 10
print(string1[2:10:2])  ## Every other item from 2nd to 10
print(string1[-8:-5:1])  ## start from 8th last elemetn and go till 5th last element in step of 1
print(string1[ ::-1])  ## Start from the end and walk back to beginning 1 itme at a time . Reversing
print(string1[2:8:-1]) ## Start from 8th item to 2nd item traverse 1 step 
```


# Diverse




---
# References
Derived From :: [[_Notes/Python - Introduction\|Python - Introduction]]
Related To :: [[_Notes/list datatype in python\|List dataype]] [[_Notes/tuple datatype in python\|Tuple Datatype]] [[_Notes/String Datatype in python\|String Datatype]] [[_Notes/Range Datatype in python\|Range Datatype]]
Leads To :: 
Opposes :: 
