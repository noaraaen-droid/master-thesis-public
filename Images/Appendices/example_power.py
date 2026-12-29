"""Hydraulic power of a turbine: P = rho * g * Q * H * eta."""

RHO = 1000  # Density of water [kg/m3]
G = 9.81    # Gravitational acceleration [m/s2]


def power(flow, head, efficiency):
    """Return the power in megawatts."""
    return RHO * G * flow * head * efficiency / 1e6


print(f"P = {power(flow=10, head=300, efficiency=0.90):.1f} MW")
