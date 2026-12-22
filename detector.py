"""Rolling-baseline z-score anomaly detector (no dependencies)."""
import statistics
from dataclasses import dataclass


@dataclass
class Anomaly:
    index: int
    value: float
    baseline_mean: float
    baseline_stdev: float
    z_score: float

    @property
    def evidence(self):
        return (f"value={self.value:.1f} baseline={self.baseline_mean:.1f} "
                f"stdev={self.baseline_stdev:.1f} z={self.z_score:.1f}")


def detect(series, window=30, k=3.0, min_samples=10):
    """Flag points more than k standard deviations from the trailing baseline.

    The baseline for index i is series[max(0, i-window):i]. Points with fewer
    than min_samples of history (cold start) are never flagged, and a flat
    (zero-variance) baseline produces no alerts.
    """
    anomalies = []
    for i, value in enumerate(series):
        baseline = series[max(0, i - window):i]
        if len(baseline) < min_samples:
            continue
        mean = statistics.mean(baseline)
        stdev = statistics.pstdev(baseline)
        if stdev == 0:
            continue
        z = (value - mean) / stdev
        if abs(z) >= k:
            anomalies.append(Anomaly(i, value, mean, stdev, z))
    return anomalies
