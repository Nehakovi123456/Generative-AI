import sys
import requests
import time
import subprocess

print("=" * 60)
print("FLASK SERVER DIAGNOSTIC TEST")
print("=" * 60)

# Step 1: Check if model files exist
print("\n1. Checking for required model files...")
import os

files_needed = [
    'resume_classifier_model.pkl',
    'tfidf_vectorizer.pkl',
]

for file in files_needed:
    if os.path.exists(file):
        print(f"   ✓ {file} found")
    else:
        print(f"   ✗ {file} NOT FOUND (this will cause fallback mode)")

# Step 2: Try to import Flask and required libraries
print("\n2. Checking required Python packages...")
packages = ['flask', 'flask_cors', 'PyPDF2', 'sklearn']
for package in packages:
    try:
        __import__(package)
        print(f"   ✓ {package} installed")
    except ImportError:
        print(f"   ✗ {package} NOT INSTALLED - please run: pip install {package}")

# Step 3: Start the Flask server in a subprocess
print("\n3. Starting Flask server...")
print("   Running: python app.py")
print("-" * 60)

server_process = subprocess.Popen(
    [sys.executable, 'app.py'],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

# Give the server 3 seconds to start
time.sleep(3)

# Check if process is still running
if server_process.poll() is not None:
    stdout, stderr = server_process.communicate()
    print("   ✗ Flask server CRASHED on startup!")
    print("\n   STDOUT:")
    print(stdout)
    print("\n   STDERR:")
    print(stderr)
    sys.exit(1)

print("   ✓ Flask server started successfully")

# Step 4: Test the /analyze endpoint
print("\n4. Testing /analyze endpoint...")
try:
    # Create a test request
    response = requests.post(
        'http://127.0.0.1:5000/analyze',
        data={'job_description': 'Test'},
        files={}
    )
    print(f"   ✓ Server responded with status: {response.status_code}")
    print(f"   Response: {response.text[:200]}")
except Exception as e:
    print(f"   ✗ Could not reach server: {e}")

# Cleanup
print("\n5. Stopping server...")
server_process.terminate()
print("   ✓ Server stopped")

print("\n" + "=" * 60)
print("DIAGNOSTIC TEST COMPLETE")
print("=" * 60)
