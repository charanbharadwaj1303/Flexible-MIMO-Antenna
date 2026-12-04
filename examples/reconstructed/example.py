"""Reconstructed scalar RF utility; no original antenna simulation data."""
import math
def return_loss_db(magnitude):
    if not math.isfinite(magnitude) or not 0 <= magnitude <= 1:
        raise ValueError("Expected passive reflection magnitude between 0 and 1")
    return math.inf if magnitude == 0 else -20 * math.log10(magnitude)
