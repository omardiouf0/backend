#!/usr/bin/env python
"""Simple script to start the UMMISCO FastAPI server."""
import subprocess
import time
import urllib.request
import json
import os
import sys


def kill_process_on_port(port: int):
    """Kill any process running on the specified port."""
    try:
        # Use netstat to find processes on the port
        result = subprocess.run(
            ['netstat', '-ano'],
            capture_output=True,
            encoding='utf-8',
            errors='replace'
        )
        
        if result.stdout:
            for line in result.stdout.split('\n'):
                if f':{port}' in line and 'LISTENING' in line:
                    parts = line.split()
                    if len(parts) >= 5:
                        pid = parts[-1]
                        try:
                            pid_int = int(pid)
                            print(f"Killing process {pid_int} on port {port}...")
                            subprocess.run(['taskkill', '/PID', str(pid_int), '/F'], capture_output=True)
                        except ValueError:
                            pass
    except Exception as e:
        print(f"Warning: Could not check for processes on port {port}: {e}")


def main():
    port = 8000
    
    print("Checking for processes on port {}...".format(port))
    kill_process_on_port(port)
    
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    print("Starting Uvicorn server...")
    print("Working directory: {}".format(script_dir))
    
    # Start server using uvicorn directly
    server_process = subprocess.Popen(
        [sys.executable, '-m', 'uvicorn', 'app.main:app', '--host', '0.0.0.0', '--port', str(port)],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        encoding='utf-8',
        errors='replace',
        cwd=script_dir
    )
    
    # Wait for server to start
    print("Waiting for server to start...")
    time.sleep(3)
    
    # Test endpoints
    print("\nTesting endpoints:")
    
    base_url = f'http://127.0.0.1:{port}'
    
    # Test 1: Health check
    try:
        with urllib.request.urlopen(f'{base_url}/api/health/') as response:
            print("Health check: {} - {}".format(response.status, response.read().decode()))
    except Exception as e:
        print("Health check failed: {}".format(e))
    
    # Test 2: Axes with pagination
    try:
        with urllib.request.urlopen(f'{base_url}/api/axes/?page=1&limit=5') as response:
            data = json.loads(response.read().decode())
            print("Axes pagination: {}".format(response.status))
            print("  - Items: {}, Total: {}, Pages: {}".format(
                len(data.get('items', [])), data.get('total', 0), data.get('pages', 0))
            )
    except Exception as e:
        print("Axes pagination failed: {}".format(e))
    
    # Test 3: Search
    try:
        with urllib.request.urlopen(f'{base_url}/api/search/axes/') as response:
            print("Search axes: {}".format(response.status))
    except Exception as e:
        print("Search failed: {}".format(e))
    
    print("\nServer is running!")
    print("You can now use:")
    print("  - {} for Swagger UI".format(f'{base_url}/docs'))
    print("  - {} for health check".format(f'{base_url}/api/health/'))
    print("  - {} for paginated axes".format(f'{base_url}/api/axes/?page=1&limit=5'))
    
    # Keep server running
    print("\nPress Ctrl+C to stop the server...")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping server...")
        server_process.terminate()
        server_process.wait()


if __name__ == '__main__':
    main()
