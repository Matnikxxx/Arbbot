import os

# Offline tests must not wait on the real API throttle.
os.environ.setdefault("TWELVE_DATA_MIN_INTERVAL", "0")
