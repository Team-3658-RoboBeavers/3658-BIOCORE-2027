# CAN network

Source of truth: repo `docs/CAN-Networks.md` (bus owners and ID table) and `src/main/java/frc/robot/RobotCAN.java`.
Change all three together (the doc, the code and the commissioning record), never one alone.

## Rules of the road
- Systemcore has independent buses `CAN_S0`–`CAN_S4`. IDs must be unique **per bus**. Never connect
  two Systemcore buses together.
- Each populated bus needs exactly two end terminations. Unpowered CAN-H to CAN-L reads about 60 Ω
  (two 120 Ω in parallel). Check where termination is built in or switched on the actual hardware
  (docs/Robot-Commissioning.md step 2). Don't copy roboRIO assumptions.
- Plan new mechanisms onto their owner bus (CAN_S1 intake, CAN_S2 indexer, CAN_S3 scoring,
  CAN_S4 auxiliary) and add rows to the ID table before writing code.

## Bus load
Every Kraken (Talon FX) and sensor adds periodic status frames. Watch bus utilization during
commissioning (record min and max per bus on the worksheet). If a bus runs high, slow down status
signals the code doesn't use (Phoenix 6 signal update frequencies) before adding hardware.
Spreading mechanisms across Systemcore's buses is the first tool. A CANivore (rule preview: allowed in 2027) is
a second option. With Phoenix Pro it also enables CAN FD and timesync features (CTRE feature
breakdown, S-013). Confirm legality in the manual.

## Device setup
Use the Systemcore-compatible Phoenix Tuner X to discover, name, update firmware and set IDs, one bus
at a time, robot disabled (docs/CAN-Networks.md sequence). Record serial numbers and firmware.
Confirm each Kraken shows Pro licensed (`getIsProLicensed()` in code, or Tuner X).
