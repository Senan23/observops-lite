"""Deterministic demo: latency baseline with an injected spike."""
from detector import detect


def main():
    series = [120 + ((i * 7) % 11) - 5 for i in range(60)]
    series[45] = 480
    series[46] = 510
    anomalies = detect(series)
    if not anomalies:
        print("No anomalies detected.")
        return
    for anomaly in anomalies:
        print("ANOMALY BRIEF")
        print(f"  signal:    latency_ms at sample {anomaly.index}")
        print(f"  evidence:  {anomaly.evidence}")
        print("  suggested: check recent deploys and downstream dependencies")
        print("  action:    awaiting human approval (nothing auto-remediated)")


if __name__ == "__main__":
    main()
