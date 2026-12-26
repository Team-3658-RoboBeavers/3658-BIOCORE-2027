# Failure analysis (A36)

1. **Preserve the evidence.** Photograph the part before touching it. Save the robot logs, the
   match video and the Driver Station logs. Note the match number, the robot state and the battery.
2. **Describe the symptom precisely:** expected versus observed, when it started, and whether it
   repeats.
3. **Fracture or failure clues** (mechanical): a clean, flat break with beach marks suggests
   fatigue (cyclic load: look for a stress riser); a distorted or necked break suggests overload;
   worn or polished surfaces suggest misalignment or wear; elongated holes suggest a loose joint
   or bearing load on a fastener.
4. **Rank the causes** with the evidence for and against each. Use 5 Whys to move from the
   proximate cause ("bolt sheared") to the root cause ("joint designed in single shear with no
   preload, and the hard stop hits it every cycle").
5. **Smallest reliable fix now**, a fallback if it fails, and a permanent fix logged as an ECR
   (frc-robot-architecture gates.md).
6. **Verify** with a repeat test (test-plan.md §Reliability) and update the FMEA occurrence score.

Software and electrical faults: follow the frc-java skill's debugging section (evidence → logs →
ranked causes → smallest fix → verify) and check CAN and power first for intermittent problems.
