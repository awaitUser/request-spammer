"""
Load Testing Examples

This file demonstrates various ways to use the load testing tool
for different testing scenarios and objectives.
"""

# EXAMPLE 1: Basic Load Test
# Test a single endpoint with 10 concurrent users for 1 minute
# Command:
#   python load_test.py http://localhost:8000 --users 10 --time 1m

# EXAMPLE 2: Stress Testing
# Gradually increase load to find breaking point
# Command:
#   python load_test.py http://localhost:8000 --users 100 --spawn-rate 10 --time 5m

# EXAMPLE 3: Long-Duration Stability Test
# Run for extended period to check for memory leaks/degradation
# Command:
#   python load_test.py https://api.example.com --users 20 --time 30m --headless

# EXAMPLE 4: Export Results for Analysis
# Generate CSV and HTML reports
# Command:
#   python load_test.py http://localhost:3000 --users 50 --time 10m --csv results --html report.html

# EXAMPLE 5: Quick Health Check
# Single user, minimal wait time
# Command:
#   python load_test.py http://localhost:8000 --users 1 --time 30s

# EXAMPLE 6: High Concurrency Test
# Test system behavior under high concurrent load
# Command:
#   python load_test.py http://api.example.com --users 500 --spawn-rate 20 --time 2m

# EXAMPLE 7: Slow Ramp-Up Test
# Gradually increase users to avoid connection storms
# Command:
#   python load_test.py http://localhost:5000 --users 100 --spawn-rate 2 --time 10m

# ============================================================================
# SCENARIO-SPECIFIC TESTS
# ============================================================================

# TESTING DIFFERENT USER BEHAVIORS:
# Edit locustfile.py to use different user classes from scenarios.py

# For REST API testing:
# In locustfile.py, change:
#   from scenarios import APILoadTestUser as LoadTestUser
# Then run:
#   python load_test.py http://api.localhost:8000 --users 50

# For Website testing:
# In locustfile.py, change:
#   from scenarios import WebsiteLoadTestUser as LoadTestUser
# Then run:
#   python load_test.py http://localhost:3000 --users 100

# For Stress testing:
# In locustfile.py, change:
#   from scenarios import HighStressUser as LoadTestUser
# Then run:
#   python load_test.py http://localhost:8000 --users 200 --time 5m

# ============================================================================
# INTERPRETATION GUIDE
# ============================================================================

# Successful Test Indicators:
#   ✓ All requests complete with minimal failures (<1%)
#   ✓ Response times remain stable over the test duration
#   ✓ No increasing error rate as time progresses
#   ✓ CPU and memory usage stay reasonable
#   ✓ No connection timeouts or network errors

# Warning Signs:
#   ⚠ Response times increase dramatically over time (memory leak?)
#   ⚠ Failure rate increases as test progresses (degrading performance)
#   ⚠ Connection refused or timeout errors (service overloaded)
#   ⚠ Consistent 500 errors (application crashes or bugs)
#   ⚠ RPS decreases over time (connection limits hit)

# Performance Metrics to Track:
#   - Average Response Time: Should be consistent
#   - 95th Percentile Response Time: Indicates tail latency
#   - Max Response Time: Helps identify problematic requests
#   - RPS (Requests Per Second): Shows throughput capacity
#   - Failure Rate: Percentage of failed requests

# ============================================================================
# BEST PRACTICES
# ============================================================================

# 1. Start Small
#    Begin with low user counts to establish baseline:
#      python load_test.py http://localhost:8000 --users 5 --time 1m

# 2. Gradually Increase Load
#    After baseline test, increase users:
#      python load_test.py http://localhost:8000 --users 20 --time 2m
#      python load_test.py http://localhost:8000 --users 50 --time 3m

# 3. Monitor While Testing
#    Watch server metrics (CPU, memory, disk I/O) in another terminal
#    Use tools like: top, htop, vmstat, iostat

# 4. Document Results
#    Always use --csv and --html to save results:
#      python load_test.py http://localhost:8000 --users 100 --time 5m \
#          --csv baseline --html baseline_report.html

# 5. Test Different Scenarios
#    Test peak hours, off-hours, and normal patterns
#    Test with realistic request distributions (API tests use 70% reads, 30% writes)

# 6. Identify Bottlenecks
#    Run tests with different user patterns to find issues:
#    - CPU-intensive endpoints
#    - Database query bottlenecks
#    - Third-party API timeouts

# ============================================================================
# REAL-WORLD EXAMPLE WORKFLOW
# ============================================================================

# Phase 1: Baseline Testing
#   python load_test.py http://myapp.local:8000 --users 10 --time 5m --html baseline.html

# Phase 2: Ramp-Up Testing
#   python load_test.py http://myapp.local:8000 --users 50 --spawn-rate 5 --time 10m --csv rampup

# Phase 3: Stress Testing
#   python load_test.py http://myapp.local:8000 --users 200 --spawn-rate 20 --time 10m --csv stress

# Phase 4: Endurance Testing
#   python load_test.py http://myapp.local:8000 --users 100 --time 1h --csv endurance

# Phase 5: Spike Testing
#   python load_test.py http://myapp.local:8000 --users 500 --spawn-rate 50 --time 5m --csv spike

# Review Results
#   - Compare all CSV files: baseline_stats.csv, rampup_stats.csv, etc.
#   - Look at HTML reports for visualizations
#   - Identify at what load level the system starts degrading
