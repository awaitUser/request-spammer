# Load Testing Project

> **⚠️ Note:** This project was made for fun and will likely not be updated. It's provided as-is for educational and testing purposes.

A professional-grade load testing tool built with **Locust** for testing HTTP services under concurrent load.

## 📋 Features

- **Easy-to-use CLI interface** - Simple command-line arguments for common scenarios
- **Web UI Dashboard** - Real-time monitoring of test progress and statistics
- **Flexible Test Scenarios** - Easily customize request patterns and endpoints
- **Detailed Reporting** - Export results as CSV and HTML reports
- **Error Handling** - Automatic logging and monitoring of failures
- **Configurable Load** - Control number of users, spawn rate, and test duration

## 🚀 Quick Start

### Installation

```bash
pip install locust requests
```

### Basic Usage

Run with default settings (1 user):
```bash
python load_test.py http://localhost:8000
```

### Common Examples

**Test with 10 concurrent users:**
```bash
python load_test.py http://localhost:8000 --users 10
```

**Run for 5 minutes with 50 users:**
```bash
python load_test.py https://api.example.com --users 50 --time 5m
```

**Headless mode with CSV export:**
```bash
python load_test.py http://localhost:3000 --users 100 --headless --csv results
```

**Generate HTML report:**
```bash
python load_test.py https://myapp.com --users 25 --time 2m --html report.html
```

## 📖 Usage Guide

### Command-Line Options

| Option | Short | Type | Default | Description |
|--------|-------|------|---------|-------------|
| `url` | - | string | required | Target URL to test |
| `--users` | `-u` | int | 1 | Number of concurrent users |
| `--spawn-rate` | `-r` | float | 1 | Users spawned per second |
| `--time` | `-t` | string | ∞ | Test duration (e.g., 1m, 5m30s) |
| `--headless` | - | flag | false | Run without web UI |
| `--csv` | - | string | - | Export CSV results |
| `--html` | - | string | - | Generate HTML report |

### Understanding the Results

When running the load test, you'll see:

- **Request Count** - Total successful and failed requests
- **Response Time** - Min, max, average response times (in ms)
- **RPS** - Requests per second throughput
- **Failure Rate** - Percentage of failed requests
- **Status Codes** - Distribution of HTTP status codes

### Web UI Features

When running without `--headless`:

1. **Statistics** - Real-time request metrics
2. **Charts** - Response time and throughput graphs
3. **Failures** - List of failed requests
4. **Users** - Current number of active users

Access the UI at: **http://localhost:8089**

## 🔧 Customizing Test Scenarios

Edit `locustfile.py` to customize:

```python
# Change request endpoints
@task
def custom_endpoint(self):
    self.client.get("/your-endpoint")

# Add POST requests
@task
def create_resource(self):
    self.client.post("/api/resources", json={"key": "value"})

# Adjust task weights
@task(5)  # This task runs 5x more frequently
def popular_endpoint(self):
    self.client.get("/popular")

# Change wait time between requests
wait_time = between(2, 5)  # 2-5 seconds between requests
```

## 📊 Analyzing Results

### CSV Output

When using `--csv results`, three files are generated:
- `results_stats.csv` - Overall statistics
- `results_stats_history.csv` - Statistics over time
- `results_failures.csv` - Failed requests

### HTML Report

The `--html report.html` flag generates a comprehensive report with:
- Summary statistics
- Response time charts
- Failure analysis
- Timeline graphs

## ⚠️ Important Notes

1. **Always test your own infrastructure** - Only use this tool on systems you own or have explicit permission to test
2. **Start small** - Begin with few users and gradually increase
3. **Monitor resources** - Watch server CPU/memory during tests
4. **Read the logs** - Check for error patterns that indicate issues

## 🐛 Troubleshooting

### Connection refused errors
- Ensure the target service is running
- Check the URL is correct
- Verify firewall/network connectivity

### Too many open files
- Reduce the number of concurrent users
- Increase `--spawn-rate` to spawn users more slowly

### Slow spawn rate
- Increase `--spawn-rate` to spawn users faster
- Example: `--spawn-rate 10` spawns 10 users per second

## 📚 Additional Resources

- [Locust Documentation](https://locust.io)
- [HTTP Methods in Requests](https://docs.python-requests.org/en/latest/)
- [Load Testing Best Practices](https://en.wikipedia.org/wiki/Load_testing)

## 📝 License

This tool is provided as-is for legitimate testing purposes.
