# Concept generation

## Method
1. **Function decomposition.** List the functions the robot must perform (acquire, store,
   transfer, score at location X, climb, defend). Keep them solution-free.
2. **Morphological chart.** For each function, list 3+ ways to do it. Combine them into whole-robot
   concepts that make sense together (shared motion, packaging, CG).
3. **Always include:**
   - **Minimum viable robot (MVR):** the simplest robot that scores reliably. It is the fallback
     and the schedule anchor.
   - **Target robot:** the best robot the team can realistically finish and tune.
   - **Stretch:** higher ceiling, higher risk. It earns its place only if the decision matrix
     says so.
4. **Benchmark.** Look at publicly documented robots from earlier seasons with similar tasks.
   Learn the principles, not exact designs. Earlier-season geometry does not apply to 2027.
5. For each concept, record: sketch or CAD link, main mechanisms, estimated weight (budgets.md),
   number of motors, programming complexity, the riskiest assumption, and the prototype that
   would retire that risk.

## Concept card template

```
Concept: <name>
Strategy fit: which ranked capabilities it delivers (requirements §1)
Mechanisms: <list>             Motors: <n, which>     Est. weight: <kg, from budget>
Riskiest assumption: <...>     Retire it by: <prototype/test, days>
Build complexity: L/M/H        Code complexity: L/M/H  Driver load: L/M/H
```
