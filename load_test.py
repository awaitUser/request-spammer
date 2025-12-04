#!/usr/bin/env python3
"""
Load Testing CLI Tool

A command-line interface for running load tests with Locust.
Simplifies common load testing scenarios without requiring manual Locust CLI configuration.

Usage:
    python load_test.py http://localhost:8000 --users 10 --time 1m
    python load_test.py https://api.example.com --users 50 --spawn-rate 5 --time 5m --headless
"""

import argparse
import subprocess
import sys
import os
from pathlib import Path


def validate_url(url):
    """Validate that the URL is properly formatted."""
    if not url.startswith(('http://', 'https://')):
        raise argparse.ArgumentTypeError(
            f"URL must start with 'http://' or 'https://'. Got: {url}"
        )
    return url


def run_load_test(args):
    """Execute the Locust load test with provided arguments."""
    
    # Build the Locust command
    locust_cmd = [
        'locust',
        '-f', 'locustfile.py',
        '--host', args.url,
        '--users', str(args.users),
        '--spawn-rate', str(args.spawn_rate),
    ]
    
    # Add optional arguments
    if args.time:
        locust_cmd.extend(['--run-time', args.time])
    
    if args.headless:
        locust_cmd.append('--headless')
    
    if args.csv:
        locust_cmd.extend(['--csv', args.csv])
    
    if args.html:
        locust_cmd.extend(['--html', args.html])
    
    print("\n" + "=" * 70)
    print("LOAD TEST CONFIGURATION")
    print("=" * 70)
    print(f"Target URL:        {args.url}")
    print(f"Concurrent Users:  {args.users}")
    print(f"Spawn Rate:        {args.spawn_rate} users/second")
    print(f"Run Time:          {args.time or 'Until stopped manually'}")
    print(f"Headless Mode:     {'Yes' if args.headless else 'No'}")
    if args.csv:
        print(f"CSV Output:        {args.csv}")
    if args.html:
        print(f"HTML Report:       {args.html}")
    print("=" * 70)
    print()
    
    # Run the Locust process
    try:
        result = subprocess.run(locust_cmd, check=False)
        sys.exit(result.returncode)
    except FileNotFoundError:
        print("\n❌ Error: Locust is not installed or not found in PATH")
        print("Please install it with: pip install locust")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\nLoad test interrupted by user.")
        sys.exit(130)


def main():
    parser = argparse.ArgumentParser(
        description='Load Testing Tool - Test HTTP services with simulated concurrent users',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python load_test.py http://localhost:8000
  python load_test.py https://api.example.com --users 50 --time 5m
  python load_test.py http://localhost:3000 --users 100 --spawn-rate 10 --headless --csv results
  python load_test.py https://myapp.com --users 25 --time 2m --html report.html

Tips:
  - Use --headless mode for non-interactive testing
  - Add --csv and --html flags to export detailed reports
  - Adjust --spawn-rate if users spawn too quickly (causes connection errors)
  - Use Ctrl+C to stop the test at any time
        """,
    )
    
    parser.add_argument(
        'url',
        type=validate_url,
        help='Target URL to load test (e.g., http://localhost:8000)'
    )
    
    parser.add_argument(
        '-u', '--users',
        type=int,
        default=1,
        help='Number of concurrent users to simulate (default: 1)'
    )
    
    parser.add_argument(
        '-r', '--spawn-rate',
        type=float,
        default=1,
        help='Number of users spawned per second (default: 1)'
    )
    
    parser.add_argument(
        '-t', '--time',
        default=None,
        help='Total run time (e.g., 1m, 5m30s, 60s). Leave empty to run until stopped.'
    )
    
    parser.add_argument(
        '--headless',
        action='store_true',
        help='Run in headless mode without the web UI'
    )
    
    parser.add_argument(
        '--csv',
        default=None,
        help='Export results to CSV file (provide filename prefix, e.g., "results")'
    )
    
    parser.add_argument(
        '--html',
        default=None,
        help='Generate an HTML report (provide filename, e.g., "report.html")'
    )
    
    args = parser.parse_args()
    
    # Validate spawn rate
    if args.spawn_rate <= 0:
        parser.error("Spawn rate must be greater than 0")
    
    # Validate users
    if args.users <= 0:
        parser.error("Number of users must be greater than 0")
    
    # Run the load test
    run_load_test(args)


if __name__ == '__main__':
    main()
