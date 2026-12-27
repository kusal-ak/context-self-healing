import random

def simulate_self_healing(sync_delay_ms=50, trials=200):
    """
    Compares:
      1. Context-Blind Local Threshold (drops traffic immediately when load > 90%)
      2. Cross-Layer Context-Aware Controller (verifies control-plane session auth + priority,
         subject to cross-layer telemetry synchronization delay)
    """
    threshold_false_positives = 0
    context_false_positives = 0
    threshold_sla_violations = 0
    context_sla_violations = 0

    for _ in range(trials):
        is_ddos = random.choice([True, False])
        traffic_load_pct = random.uniform(91.0, 100.0)
        valid_session_ratio = random.uniform(0.02, 0.15) if is_ddos else random.uniform(0.88, 0.99)
        attack_ramp_ms = random.uniform(30, 400) if is_ddos else 500

        # Policy 1: Context-Blind Threshold Rule (0 ms local reaction)
        if traffic_load_pct > 90.0:
            if not is_ddos:
                threshold_false_positives += 1
                threshold_sla_violations += 1
            else:
                if attack_ramp_ms < 50:
                    threshold_sla_violations += 0.2

        # Policy 2: Cross-Layer Context-Aware Controller
        if sync_delay_ms > attack_ramp_ms and is_ddos:
            context_sla_violations += 1
        else:
            if valid_session_ratio < 0.30:
                pass  # Confirmed attack -> hard isolation
            else:
                if not is_ddos:
                    pass  # Valid flash crowd -> auto-scale capacity
                else:
                    context_false_positives += 1

    return {
        "sync_delay_ms": sync_delay_ms,
        "threshold_fp_rate": round((threshold_false_positives / (trials / 2)) * 100, 1),
        "context_fp_rate": round((context_false_positives / (trials / 2)) * 100, 1),
        "threshold_sla_loss": round(threshold_sla_violations, 1),
        "context_sla_loss": round(context_sla_violations, 1),
    }

if __name__ == "__main__":
    random.seed(42)
    print(f"{'Sync Delay (ms)':<18} | {'Blind FP (%)':<14} | {'Context FP (%)':<16} | {'Blind SLA Loss':<16} | {'Context SLA Loss':<16}")
    print("-" * 88)
    for delay in:
        res = simulate_self_healing(sync_delay_ms=delay)
        print(
            f"{res['sync_delay_ms']:<18} | "
            f"{res['threshold_fp_rate']:<14} | "
            f"{res['context_fp_rate']:<16} | "
            f"{res['threshold_sla_loss']:<16} | "
            f"{res['context_sla_loss']:<16}"
        )
