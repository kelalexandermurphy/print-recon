#!/usr/bin/env python3
"""
Automated setup script for Print Reconnaissance Tool.

This script is designed to be run by an AI agent or human operator.
It will:
1. Check Python version
2. Install dependencies
3. Configure Windows Firewall
4. Run pre-flight tests
5. Display IP address and instructions
6. Start the capture server

Usage:
    python setup.py               # Run full setup and start server
    python setup.py --check-only  # Only run checks, don't start server
    python setup.py --help        # Show help
"""

import os
import platform
import socket
import subprocess
import sys
from pathlib import Path


class Colors:
    """ANSI color codes for terminal output."""

    GREEN = "\033[92m"
    RED = "\033[91m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    BOLD = "\033[1m"
    END = "\033[0m"


def print_header(text):
    """Print formatted header."""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'=' * 80}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{text.center(80)}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'=' * 80}{Colors.END}\n")


def print_success(text):
    """Print success message."""
    print(f"{Colors.GREEN}[OK] {text}{Colors.END}")


def print_error(text):
    """Print error message."""
    print(f"{Colors.RED}[ERROR] {text}{Colors.END}")


def print_warning(text):
    """Print warning message."""
    print(f"{Colors.YELLOW}[WARN] {text}{Colors.END}")


def print_info(text):
    """Print info message."""
    print(f"{Colors.BLUE}[INFO] {text}{Colors.END}")


def check_python_version():
    """Verify Python version is 3.8 or newer."""
    print_info("Checking Python version...")

    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print_success(
            f"Python {version.major}.{version.minor}.{version.micro} detected"
        )
        return True
    else:
        print_error(
            f"Python 3.8+ required, found {version.major}.{version.minor}.{version.micro}"
        )
        return False


def check_platform():
    """Verify running on Windows."""
    print_info("Checking platform...")

    system = platform.system()
    if system == "Windows":
        print_success(f"Running on {system}")
        return True
    else:
        print_warning(f"Running on {system} (expected Windows)")
        print_info("Firewall configuration may differ on non-Windows platforms")
        return True  # Continue anyway for testing


def install_dependencies():
    """Install Python dependencies from requirements.txt."""
    print_info("Installing dependencies...")

    try:
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "-q", "-r", "requirements.txt"],
            check=True,
            capture_output=True,
            text=True,
        )
        print_success("Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"Failed to install dependencies: {e}")
        print_error(e.stderr)
        return False


def configure_firewall():
    """Configure Windows Firewall to allow port 9100."""
    print_info("Configuring Windows Firewall for port 9100...")

    if platform.system() != "Windows":
        print_warning("Not on Windows - skipping firewall configuration")
        print_info("You may need to manually allow port 9100 through your firewall")
        return True

    try:
        # Check if rule already exists
        check_cmd = [
            "powershell",
            "-Command",
            "Get-NetFirewallRule -DisplayName 'Print Capture RAW 9100' -ErrorAction SilentlyContinue",
        ]
        result = subprocess.run(check_cmd, capture_output=True, text=True)

        if result.returncode == 0 and result.stdout.strip():
            print_success("Firewall rule already exists")
            return True

        # Create new rule
        create_cmd = [
            "powershell",
            "-Command",
            "New-NetFirewallRule -DisplayName 'Print Capture RAW 9100' "
            "-Direction Inbound -LocalPort 9100 -Protocol TCP -Action Allow",
        ]

        subprocess.run(create_cmd, check=True, capture_output=True)
        print_success("Firewall rule created successfully")
        return True

    except subprocess.CalledProcessError as e:
        print_error("Failed to configure firewall")
        print_warning("You may need to run this script as Administrator")
        print_info("Or manually create firewall rule for port 9100")
        return False


def run_tests():
    """Run pytest to verify installation."""
    print_info("Running pre-flight tests...")

    try:
        result = subprocess.run(
            [sys.executable, "-m", "pytest", "tests/", "-v", "--tb=short"],
            capture_output=True,
            text=True,
        )

        if result.returncode == 0:
            # Count passed tests
            passed = result.stdout.count(" PASSED")
            print_success(f"All tests passed ({passed}/11)")
            return True
        else:
            print_error("Some tests failed")
            print(result.stdout)
            return False

    except Exception as e:
        print_error(f"Failed to run tests: {e}")
        return False


def get_local_ip():
    """Get local IP address for network configuration."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


def check_port_available(port=9100):
    """Check if port 9100 is available."""
    print_info(f"Checking if port {port} is available...")

    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.bind(("0.0.0.0", port))
        s.close()
        print_success(f"Port {port} is available")
        return True
    except OSError:
        print_error(f"Port {port} is already in use")
        print_info("Another application may be using this port")
        return False


def create_captured_directory():
    """Ensure captured directory exists."""
    Path("captured").mkdir(exist_ok=True)
    print_success("Output directory ready: captured/")
    return True


def display_configuration():
    """Display configuration information for instruments."""
    ip = get_local_ip()

    print_header("CONFIGURATION COMPLETE")

    print(f"{Colors.BOLD}Configure your instruments to print to:{Colors.END}")
    print(f"\n  {Colors.GREEN}{Colors.BOLD}IP Address: {ip}{Colors.END}")
    print(f"  {Colors.GREEN}{Colors.BOLD}Port: 9100{Colors.END}\n")

    print(f"{Colors.BOLD}Steps:{Colors.END}")
    print("  1. Anton Paar DMA 4500 M:")
    print("     Settings -> Printer -> Network Printer")
    print(f"     IP: {ip}, Port: 9100\n")

    print("  2. UV Sulphur Analyzer:")
    print("     Settings -> Printer -> Network Printer")
    print(f"     IP: {ip}, Port: 9100\n")

    print(f"{Colors.BOLD}Captured files will be saved to:{Colors.END}")
    print(f"  {os.path.abspath('captured')}\n")

    print(f"{Colors.YELLOW}{Colors.BOLD}[!] REMEMBER:{Colors.END}")
    print(f"{Colors.YELLOW}  * Photo instrument settings BEFORE changing{Colors.END}")
    print(
        f"{Colors.YELLOW}  * Restore instruments to Ricoh printer BEFORE leaving lab{Colors.END}"
    )
    print(
        f"{Colors.YELLOW}  * Test print from both instruments after restoration{Colors.END}\n"
    )


def start_server():
    """Start the capture server."""
    print_header("STARTING CAPTURE SERVER")
    print_info("Server will capture print jobs and display format information")
    print_info("Press Ctrl+C to stop the server\n")

    try:
        # Import and run the server
        from src.capture_server import main

        main()
    except KeyboardInterrupt:
        print("\n")
        print_success("Server stopped by user")
    except Exception as e:
        print_error(f"Server error: {e}")
        return False

    return True


def main():
    """Main setup workflow."""
    # Parse command line arguments
    check_only = "--check-only" in sys.argv
    show_help = "--help" in sys.argv or "-h" in sys.argv

    if show_help:
        print(__doc__)
        return 0

    print_header("PRINT RECONNAISSANCE TOOL - AUTOMATED SETUP")

    # Step 1: Check Python version
    if not check_python_version():
        return 1

    # Step 2: Check platform
    if not check_platform():
        return 1

    # Step 3: Install dependencies
    if not install_dependencies():
        print_error("Setup failed at dependency installation")
        return 1

    # Step 4: Run tests
    if not run_tests():
        print_warning("Setup completed with test failures")
        print_info("Server may still work, but some features might be broken")

    # Step 5: Create output directory
    if not create_captured_directory():
        return 1

    # Step 6: Check port availability
    if not check_port_available():
        print_warning("Port 9100 is in use - server may fail to start")

    # Step 7: Configure firewall
    if not configure_firewall():
        print_warning("Firewall configuration failed")
        print_info("You may need to manually allow port 9100")

    # Step 8: Display configuration
    display_configuration()

    # Step 9: Start server (unless --check-only)
    if check_only:
        print_success("Pre-flight checks complete!")
        print_info("Run 'python setup.py' to start the server")
        return 0
    else:
        input(f"\n{Colors.BOLD}Press ENTER to start the capture server...{Colors.END}")
        return 0 if start_server() else 1


if __name__ == "__main__":
    sys.exit(main())
