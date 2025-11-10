#!/usr/bin/env python3
"""
High script - simulates some computational work
"""
import time
import sys
import random
from datetime import datetime

def main():
    # Get instance ID if provided
    instance_id = sys.argv[1] if len(sys.argv) > 1 else "default"

    print(f"[HIGH-{instance_id}] Starting at {datetime.now().strftime('%H:%M:%S.%f')[:-3]}")

    # Simulate work with random duration
    work_duration = random.uniform(1.5, 3.0)
    steps = 5

    for i in range(steps):
        time.sleep(work_duration / steps)
        print(f"[HIGH-{instance_id}] Processing step {i+1}/{steps}...")

    print(f"[HIGH-{instance_id}] ✓ Completed at {datetime.now().strftime('%H:%M:%S.%f')[:-3]}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
