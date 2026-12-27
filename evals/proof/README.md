# Tests of JERRY's memory

| | Compared | Rules | Results |
| :--- | :--- | :--- | :--- |
| Round 1 | no memory, old memory, first version of the upgrade | [plan](PLAN.md) | [numbers](results.json) · [answers](answers.jsonl) |
| Round 2 | old memory, v0.2.0 | [plan](round-2/PLAN.md) | [numbers](round-2/results.json) · [answers](round-2/answers.jsonl) |

**Better in v0.2.0:** key facts right 78% to 92% (95% range of the gain: 4 to 25 points), right note 51 to 111 of 178.

**Not changed:** cost ($0.095 to $0.096) and time (10.7 to 10.0 s) per answer. The differences are small enough to be chance.

**Still weak:** casual questions that share few words with a note bring up the right one 26 of 89 times. Round 1 also
showed that the first version of the upgrade found fewer notes than the old memory (64 against 80 of 178). The search
was changed after that, and round 2 used new questions.

**Counted afterwards, from the same answers:** key facts missed (54 to 20 of 240) and answers with every key fact (32 to 45 of 60).

Script: [`scripts/prove_brain.py`](../../scripts/prove_brain.py)
