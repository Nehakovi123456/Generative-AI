
import sys
import os
import io
import json
from app import app

def test_analyze():
    print("Testing /analyze endpoint...")
    client = app.test_client()
    
    # Test 1: Text file (Valid)
    print("\n--- Test 1: Valid Text File ---")
    data = {
        'job_description': 'Python developer needed.',
        'resumes': (io.BytesIO(b"Python developer with 5 years experience."), 'resume.txt')
    }
    try:
        response = client.post('/analyze', data=data, content_type='multipart/form-data')
        print(f"Status Code: {response.status_code}")
        try:
            print(f"Response JSON: {json.loads(response.data)}")
        except:
            print(f"Response Text (Not JSON): {response.data.decode('utf-8')}")
    except Exception as e:
        print(f"Exception during request: {e}")

    # Test 2: Invalid PDF (Should be handled gracefully)
    print("\n--- Test 2: Invalid PDF ---")
    data_pdf = {
        'job_description': 'Python developer needed.',
        'resumes': (io.BytesIO(b"Not a real PDF"), 'resume.pdf')
    }
    try:
        response = client.post('/analyze', data=data_pdf, content_type='multipart/form-data')
        print(f"Status Code: {response.status_code}")
        try:
            print(f"Response JSON: {json.loads(response.data)}")
        except:
            print(f"Response Text (Not JSON): {response.data.decode('utf-8')}")
    except Exception as e:
        print(f"Exception during request: {e}")

    # Test 3: Binary file as .txt (Trigger UnicodeDecodeError)
    print("\n--- Test 3: Binary file as .txt ---")
    data_bin = {
        'job_description': 'Python developer needed.',
        'resumes': (io.BytesIO(b"\x80\x81\xFF"), 'resume.txt')
    }
    try:
        response = client.post('/analyze', data=data_bin, content_type='multipart/form-data')
        print(f"Status Code: {response.status_code}")
        try:
            print(f"Response JSON: {json.loads(response.data)}")
        except:
            print(f"Response Text (Not JSON): {response.data.decode('utf-8')}")
    except Exception as e:
        print(f"Exception during request: {e}")

if __name__ == "__main__":
    test_analyze()
