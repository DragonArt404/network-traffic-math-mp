import numpy as np

# Spatial layout: Nodes A, B, C positions
NODES = {
    'A': (0.0, 0.0),
    'B': (1.0, 0.0),
    'C': (2.0, 0.0)
}

# Time parameters (in hours)
T_START = 0.0
T_END = 24.0
NUM_STEPS = 1440  # 1 step per minute, representing simulation domain

# Service Rates (mu_i) - Base rates how fast nodes clear loads
SERVICE_RATES = {
    'A': 25.0,
    'B': 30.0,
    'C': 20.0
}

# Base Arrival Rates (off-peak, packets/sec)
BASE_RATES = {
    'A': 10.0,
    'B': 15.0,
    'C': 12.0
}

# Density field param
ALPHA = 2.0  # Spreading factor for rho

# Vector calculus (Flow field parameter)
K_FLOW = 1.0  # Flow constant: F = -k * grad(rho)
