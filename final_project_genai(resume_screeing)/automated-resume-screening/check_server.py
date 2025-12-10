import subprocess
import time
import sys

print("Attempting to start Flask server...")
print("=" * 60)

# Start Flask
process = subprocess.Popen(
    [sys.executable, 'app.py'],
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True
)

# Capture output for 5 seconds
for _ in range(5):
    line = process.stdout.readline()
    if line:
        print(line.strip())
    time.sleep(0.2)

print("=" * 60)

if process.poll() is None:
    print("✓ Server is RUNNING (process still active)")
    process.terminate()
else:
    print("✗ Server CRASHED (process ended)")
    print("\nRemaining output:")
    for line in process.stdout:
        print(line.strip())
