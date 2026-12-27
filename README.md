Cross-Layer Context-Aware Self-Healing Simulation (DC12 Prototype)


Overview

This repository provides an experimental simulation exploring closed-loop autonomous network self-healing under high-volume traffic events. It compares two recovery strategies when link utilization exceeds 90%:
1. Context-Blind Local Threshold: Immediately drops/throttles excess traffic based solely on transport-layer load (0 ms reaction delay).
2. Cross-Layer Context-Aware Controller: Correlates fast transport-layer load counters with slower control-plane session authentication ratios to distinguish legitimate flash crowds from volumetric DDoS bursts before acting.

Falsifiable Hypothesis Tested

While cross-layer context eliminates false-positive blocking on valid traffic spikes, correlating upper-layer state introduces synchronization delay (10 ms to 2000 ms). This simulation tests the crossover boundary where telemetry synchronization delay causes higher SLA/buffer loss during rapid DDoS attacks than a simple local threshold rule.

How to Run

bash
python self_healing_sim.py
Use code with caution.

Key Experimental Takeaway

• Low synchronization delay (10–50 ms): Cross-layer context achieves 0% false positives on legitimate flash crowds while containing DDoS bursts effectively.
• High synchronization delay (>250 ms): Fast-ramping DDoS attacks overwhelm slice buffers before upper-layer correlation completes—demonstrating the need for a hybrid architecture pairing instantaneous local fallback rules with asynchronous cross-layer context refinement.
