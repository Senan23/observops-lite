import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from detector import detect


def test_spike_detected():
    series = [120 + ((i * 7) % 11) - 5 for i in range(60)]
    series[45] = 480
    anomalies = detect(series)
    assert [a.index for a in anomalies] == [45]


def test_cold_start_silent():
    assert detect([1000, 1000, 1000]) == []
    assert detect([100] * 5 + [10000]) == []


def test_flat_series_quiet():
    assert detect([100] * 50) == []
