---
tags: [project, "#lamp", project]
aliases:
  - The Lamp
  - Beacon
status: active
related: "[[Tide-Tables]]"
---
# Lighthouse Lamp

A synthetic project about keeping a rotating lamp lit through the winter storms, written only
to exercise the chunker. It depends on [[../03-People/Keeper|the keeper]] and on [[Boat-Shed]].

## Setup

### Linux

Install the controller, then run the start script from the tower room and wait for the green light.

```bash
# this is a comment, not a heading
## neither is this
echo "[[Fake-Link]]"
```

### Windows ###

Use the service manager instead; the script is the same but the service must be registered by hand
before the first start. Details are in [[../02-Research/Tide-Tables#Spring Tides]].

## Wiring

The lamp takes twelve volts from the battery bank and the motor takes twenty-four, so there are two
separate fuses. Never swap them, because the motor fuse will not protect the lamp.

##### Fuse colors

Red is the lamp and blue is the motor. This H5 stays inside Wiring.

## Status

Lit.

## Next

- [ ] Order spare bulbs ^bulbs
