---
tags: research, tides
aliases: Tides
---

# Tide Tables

## Spring Tides

Spring tides happen shortly after a full or a new moon, when sun and moon pull along one line. The harbor floor is then dry at low water, and small boats must be moved to the outer mooring before the evening. Plan the move two days ahead.

Neap tides follow about a week later. The range is small, the water stays calm around the piles, and it is the best time to inspect the ladder and the lower lamp cable. Bring the short rope and a dry cloth.

The table in the harbor office is corrected by hand. Pressure matters: a deep low can raise the water by thirty centimeters above the printed value, and a strong high can lower it by twenty. Wind from the north adds to both effects.

The small program below prints the correction. It is one code block with an empty line inside, so it must stay in one piece:

```python
# correction in centimeters
def correction(pressure_hpa: float) -> float:

    return 1013.0 - pressure_hpa
```

Write every correction into the log with the date, the pressure, and your initials. A correction without initials is ignored by the next watch, and the printed value is used instead.

When the bell rings during a spring tide, stop all work on the ladder at once and walk back along the upper path. The lower path floods first.

## Moorings

Depth at each mooring at low water:

| Mooring | Depth | Side | Check |
| :--- | ---: | :--- | :--- |
| Mooring 01 | 1.3 m | open water side | checked by watch 2 after the morning bell |
| Mooring 02 | 1.4 m | open water side | checked by watch 3 after the morning bell |
| Mooring 03 | 1.5 m | open water side | checked by watch 1 after the morning bell |
| Mooring 04 | 1.6 m | open water side | checked by watch 2 after the morning bell |
| Mooring 05 | 1.7 m | open water side | checked by watch 3 after the morning bell |
| Mooring 06 | 1.8 m | open water side | checked by watch 1 after the morning bell |
| Mooring 07 | 1.9 m | open water side | checked by watch 2 after the morning bell |
| Mooring 08 | 2.0 m | open water side | checked by watch 3 after the morning bell |
| Mooring 09 | 2.1 m | [[Boat-Shed\|shed]] side | checked by watch 1 after the morning bell |
| Mooring 10 | 2.2 m | open water side | checked by watch 2 after the morning bell |
| Mooring 11 | 2.3 m | open water side | checked by watch 3 after the morning bell |
| Mooring 12 | 2.4 m | open water side | checked by watch 1 after the morning bell |
| Mooring 13 | 2.5 m | open water side | checked by watch 2 after the morning bell |
| Mooring 14 | 2.6 m | open water side | checked by watch 3 after the morning bell |
| Mooring 15 | 2.7 m | open water side | checked by watch 1 after the morning bell |
| Mooring 16 | 2.8 m | open water side | checked by watch 2 after the morning bell |
| Mooring 17 | 2.9 m | open water side | checked by watch 3 after the morning bell |
| Mooring 18 | 3.0 m | open water side | checked by watch 1 after the morning bell |
| Mooring 19 | 3.1 m | open water side | checked by watch 2 after the morning bell |
| Mooring 20 | 3.2 m | open water side | checked by watch 3 after the morning bell |
| Mooring 21 | 3.3 m | open water side | checked by watch 1 after the morning bell |
| Mooring 22 | 3.4 m | open water side | checked by watch 2 after the morning bell |
| Mooring 23 | 3.5 m | open water side | checked by watch 3 after the morning bell |
| Mooring 24 | 3.6 m | open water side | checked by watch 1 after the morning bell |

## Sources

Harbor office, by hand.
