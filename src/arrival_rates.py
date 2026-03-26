import numpy as np
from params import BASE_RATES

def _gaussian_peak(t, center, width, amplitude):
    """Generates a Gaussian bump around a specific time center."""
    return amplitude * np.exp(-((t - center)**2) / (2 * width**2))

def lambda_A(t):
    """Arrival rate for Node A."""
    base = BASE_RATES['A']
    # Traffic bump at 9 AM and 6 PM
    peak1 = _gaussian_peak(t, center=9.0, width=1.0, amplitude=20.0)
    peak2 = _gaussian_peak(t, center=18.0, width=1.0, amplitude=15.0)
    return base + peak1 + peak2

def lambda_B(t):
    """Arrival rate for Node B."""
    base = BASE_RATES['B']
    peak1 = _gaussian_peak(t, center=9.5, width=1.2, amplitude=25.0)
    peak2 = _gaussian_peak(t, center=18.5, width=1.0, amplitude=20.0)
    return base + peak1 + peak2

def lambda_C(t):
    """Arrival rate for Node C."""
    base = BASE_RATES['C']
    peak1 = _gaussian_peak(t, center=10.0, width=0.8, amplitude=15.0)
    # C hits high volume congestion late
    peak2 = _gaussian_peak(t, center=19.0, width=1.5, amplitude=30.0)
    return base + peak1 + peak2
