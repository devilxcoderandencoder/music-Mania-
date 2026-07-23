#!/usr/bin/env python3
"""
Music Mania - Complete Startup Script
Starts both backend and frontend with one command
"""

import os
import sys
import subprocess
import time
import platform
from pathlib import Path

# Colors for terminal output
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def print_header():
    print(f"""
{Colors.HEADER}{Colors.BOLD}
╔══════════════════════════════════════════════════════════════╗
║                 🎵 MUSIC MANIA - STARTUP                     ║
║              Complete Song Search Engine System              ║
╚══════════════════════════════════════════════════════════════╝
{Colors.ENDC}
    """)

def print_info(message):
    print(f"{Colors.OKCYAN}ℹ️  {message}{Colors.ENDC}")

def print_success(message):
    print(f"{Colors.OKGREEN}✅ {message}{Colors.ENDC}")

def print_error(message):
    print(f"{Colors.FAIL}❌ {message}{Colors.ENDC}")

def print_warning(message):
    print(f"{Colors.WARNING}⚠️  {message}{Colors.ENDC}")

def check_python_version():
    """Check if Python version is 3.8 or higher"""
    version_info = sys.version_info
    if version_info.major < 3 or (version_info.major == 3 and version_info.minor < 8):
        print_error(f"Python 3.8+ required. You have {version_info.major}.{version_info.minor}")
        sys.exit(1)
    print_success(f"Python {version_info.major}.{version_info.minor}.{version_info.micro} detected")

def check_node_version():
    """Check if Node.js is installed"""
    try:
        result = subprocess.run(['node', '--version'], capture_output=True, text=True)
        print_success(f"Node.js {result.stdout.strip()} detected")
    except FileNotFoundError:
        print_error("Node.js not found. Please install Node.js from https://nodejs.org/")
        sys.exit(1)

def setup_backend():
    """Setup and start the backend"""
    print(f"\n{Colors.BOLD}{Colors.OKBLUE}Setting up Backend (FastAPI)...{Colors.ENDC}")
    
    backend_dir = Path('backend')
    if not backend_dir.exists():
        print_error("Backend directory not found")
        return False
    
    os.chdir(backend_dir)
    
    # Check if venv exists
    venv_path = Path('venv')
    if not venv_path.exists():
        print_info("Creating virtual environment...")
        subprocess.run([sys.executable, '-m', 'venv', 'venv'], check=True)
        print_success("Virtual environment created")
    else:
        print_success("Virtual environment found")
    
    # Activate venv and install requirements
    print_info("Installing dependencies...")
    if platform.system() == 'Windows':
        activate_script = venv_path / 'Scripts' / 'pip'
    else:
        activate_script = venv_path / 'bin' / 'pip'
    
    try:
        subprocess.run([str(activate_script), 'install', '-r', 'requirements.txt'], check=True)
        print_success("Dependencies installed")
    except subprocess.CalledProcessError:
        print_error("Failed to install dependencies")
        return False
    
    # Check if .env exists
    if not Path('.env').exists():
        print_warning(".env file not found. Creating from .env.example...")
        if Path('.env.example').exists():
            with open('.env.example', 'r') as f:
                env_content = f.read()
            with open('.env', 'w') as f:
                f.write(env_content)
            print_success(".env file created. Please update API keys manually.")
    else:
        print_success(".env file found")
    
    os.chdir('..')
    return True

def setup_frontend():
    """Setup the frontend"""
    print(f"\n{Colors.BOLD}{Colors.OKBLUE}Setting up Frontend (React)...{Colors.ENDC}")
    
    frontend_dir = Path('frontend')
    if not frontend_dir.exists():
        print_error("Frontend directory not found")
        return False
    
    os.chdir(frontend_dir)
    
    # Install dependencies
    print_info("Installing npm dependencies...")
    try:
        subprocess.run(['npm', 'install'], check=True)
        print_success("npm dependencies installed")
    except subprocess.CalledProcessError:
        print_error("Failed to install npm dependencies")
        return False
    
    # Check if .env exists
    if not Path('.env').exists():
        print_warning(".env file not found. Creating from .env.example...")
        if Path('.env.example').exists():
            with open('.env.example', 'r') as f:
                env_content = f.read()
            with open('.env', 'w') as f:
                f.write(env_content)
            print_success(".env file created")
    else:
        print_success(".env file found")
    
    os.chdir('..')
    return True

def start_services():
    """Start both backend and frontend services"""
    print(f"\n{Colors.BOLD}{Colors.OKGREEN}Starting Services...{Colors.ENDC}")
    
    processes = []
    
    # Start backend
    print_info("Starting Backend on http://localhost:8000...")
    backend_process = subprocess.Popen(
        [sys.executable, 'main.py'],
        cwd='backend',
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    processes.append(('Backend', backend_process))
    time.sleep(3)  # Wait for backend to start
    
    # Start frontend
    print_info("Starting Frontend on http://localhost:3000...")
    if platform.system() == 'Windows':
        frontend_process = subprocess.Popen(
            ['cmd', '/c', 'npm', 'start'],
            cwd='frontend',
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
    else:
        frontend_process = subprocess.Popen(
            ['npm', 'start'],
            cwd='frontend',
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
    processes.append(('Frontend', frontend_process))
    
    print(f"\n{Colors.OKGREEN}{Colors.BOLD}")
    print("╔════════════════════════════════════════════════════════════════╗")
    print("║                    🎉 SERVICES STARTED 🎉                      ║")
    print("╠════════════════════════════════════════════════════════════════╣")
    print("║  🔗 Frontend:        http://localhost:3000                     ║")
    print("║  🔗 Backend:         http://localhost:8000                     ║")
    print("║  📚 API Docs:        http://localhost:8000/docs               ║")
    print("║  🔑 Admin Panel:     http://localhost:3000/admin              ║")
    print("║                      (admin / admin123)                        ║")
    print("║                                                                ║")
    print("║  📢 Main Channel:    https://t.me/renderflowofcbothub         ║")
    print("║  📖 User Guide:      https://t.me/+SPCfo4sKm7NmYzE1           ║")
    print("║  🆘 Support:         https://t.me/renderflowsupportofficialbot║")
    print("╚════════════════════════════════════════════════════════════════╝")
    print(f"{Colors.ENDC}")
    
    print_info("Press Ctrl+C to stop all services")
    
    try:
        while True:
            time.sleep(1)
            for name, process in processes:
                if process.poll() is not None:
                    print_error(f"{name} process terminated unexpectedly")
    except KeyboardInterrupt:
        print(f"\n{Colors.WARNING}")
        print("Shutting down services...")
        for name, process in processes:
            process.terminate()
            try:
                process.wait(timeout=5)
                print_success(f"{name} stopped")
            except subprocess.TimeoutExpired:
                process.kill()
                print_success(f"{name} force stopped")
        print(f"{Colors.ENDC}")
        print_success("All services stopped")

def main():
    """Main function"""
    try:
        print_header()
        
        # Check requirements
        print(f"{Colors.BOLD}{Colors.OKBLUE}Checking Requirements...{Colors.ENDC}")
        check_python_version()
        check_node_version()
        
        # Setup services
        print(f"\n{Colors.BOLD}{Colors.OKBLUE}Setting up services...{Colors.ENDC}")
        if not setup_backend():
            print_error("Backend setup failed")
            sys.exit(1)
        if not setup_frontend():
            print_error("Frontend setup failed")
            sys.exit(1)
        
        print_success("All services configured successfully")
        
        # Start services
        start_services()
        
    except KeyboardInterrupt:
        print(f"\n{Colors.WARNING}Interrupted by user{Colors.ENDC}")
        sys.exit(0)
    except Exception as e:
        print_error(f"An error occurred: {str(e)}")
        sys.exit(1)

if __name__ == '__main__':
    main()
