#!/usr/bin/env python3
"""
Run the 'high' script three times in parallel
"""
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime

def run_high_instance(instance_id):
    """Run a single instance of the high script"""
    try:
        result = subprocess.run(
            [sys.executable, "high.py", str(instance_id)],
            capture_output=True,
            text=True,
            check=True
        )
        return {
            "instance": instance_id,
            "success": True,
            "stdout": result.stdout,
            "stderr": result.stderr
        }
    except subprocess.CalledProcessError as e:
        return {
            "instance": instance_id,
            "success": False,
            "stdout": e.stdout,
            "stderr": e.stderr,
            "error": str(e)
        }

def main():
    print("=" * 70)
    print("PARALLEL HIGH RUNS - Running 3 instances in parallel")
    print(f"Started at: {datetime.now().strftime('%H:%M:%S.%f')[:-3]}")
    print("=" * 70)
    print()

    # Run three instances in parallel
    instances = [1, 2, 3]

    with ProcessPoolExecutor(max_workers=3) as executor:
        # Submit all tasks
        futures = {executor.submit(run_high_instance, i): i for i in instances}

        # Process results as they complete
        for future in as_completed(futures):
            instance_id = futures[future]
            try:
                result = future.result()
                if result["success"]:
                    print(result["stdout"])
                    if result["stderr"]:
                        print(f"[STDERR-{instance_id}]", result["stderr"])
                else:
                    print(f"[ERROR] Instance {instance_id} failed:")
                    print(result.get("error", "Unknown error"))
                    if result["stdout"]:
                        print(result["stdout"])
                    if result["stderr"]:
                        print(result["stderr"])
            except Exception as e:
                print(f"[ERROR] Instance {instance_id} raised exception: {e}")

    print()
    print("=" * 70)
    print(f"All instances completed at: {datetime.now().strftime('%H:%M:%S.%f')[:-3]}")
    print("=" * 70)

if __name__ == "__main__":
    sys.exit(main())
