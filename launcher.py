#!/usr/bin/env python3
"""
Launcher script for JunOS Serial Launcher and Management Port Configuration
This script starts both applications on different ports for seamless integration
"""

import subprocess
import time
import sys
import os
from threading import Thread

def run_main_app():
    """Run the main JunOS Serial Launcher application"""
    print("Starting JunOS Serial Launcher on port 5000...")
    subprocess.run([sys.executable, "main_app.py"])  # Update with your actual filename

def run_management_config():
    """Run the Management Port Configuration application"""
    print("Starting Management Port Configuration on port 5001...")
    subprocess.run([sys.executable, "reset.py"])  # Update with your actual filename

def run_ip_config():
    """Run the IP Configuration application"""
    print("Starting IP Config on port 5002...")  # Fixed port number
    subprocess.run([sys.executable, "ip_config.py"])

def main():
    """Main launcher function"""
    print("=" * 60)
    print("    JunOS Serial Launcher - Management Configuration")
    print("=" * 60)
    print()
    print("Starting all applications...")
    print("• Main Application: http://localhost:5000")
    print("• Management Config: http://localhost:5001")  # Fixed description
    print("• IP Config: http://localhost:5002")
    print()
    print("Press Ctrl+C to stop all applications")
    print("=" * 60)
    print()
    
    try:
        # Start all applications in separate threads
        main_thread = Thread(target=run_main_app, daemon=True)
        config_thread = Thread(target=run_management_config, daemon=True)
        ip_thread = Thread(target=run_ip_config, daemon=True)  # Added missing thread
        
        main_thread.start()
        time.sleep(2)  # Give the main app time to start
        
        config_thread.start()
        time.sleep(1)  # Brief delay between starts
        
        ip_thread.start()  # Start the IP config thread
        
        # Keep the main thread alive
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n" + "=" * 60)
        print("Shutting down applications...")
        print("=" * 60)
        sys.exit(0)

if __name__ == "__main__":
    main()