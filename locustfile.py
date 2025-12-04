"""
Locust Load Testing Script

A simple and flexible load testing tool for testing HTTP services.
Locust simulates multiple concurrent users making requests to your target service.

Installation:
    pip install locust requests

Usage:
    locust -f locustfile.py --host=http://target-url.com
    
    Then open http://localhost:8089 in your browser to start the test.

Command-line Options:
    --host              Target URL (e.g., http://localhost:8000)
    -u, --users         Number of concurrent users (default: 1)
    -r, --spawn-rate    Users spawned per second (default: 1)
    -t, --run-time      Total run time (e.g., 1m, 5m30s)
    --headless          Run in headless mode without web UI
    -c, --clients       Deprecated, use --users instead
"""

from locust import HttpUser, task, between, events
import time
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class LoadTestUser(HttpUser):
    """
    Defines the behavior of a simulated user.
    Each user will perform the tasks defined below.
    """
    
    # Wait time between requests (in seconds)
    # between(1, 2) means wait 1-2 seconds between requests
    wait_time = between(1, 2)
    
    @task
    def index(self):
        """
        Simulate a user accessing the homepage.
        The weight parameter determines how often this task is executed.
        Weight of 3 means this task runs 3x more often than others.
        """
        try:
            self.client.get("/", name="GET /")
        except Exception as e:
            logger.error(f"Error accessing homepage: {e}")
    
    @task(2)
    def api_endpoint(self):
        """
        Simulate a user making API requests.
        Weight of 2 means this task runs twice as often as tasks with weight 1.
        """
        try:
            response = self.client.get("/api/data", name="GET /api/data")
            if response.status_code != 200:
                logger.warning(f"Unexpected status code: {response.status_code}")
        except Exception as e:
            logger.error(f"Error accessing API endpoint: {e}")
    
    @task
    def slow_endpoint(self):
        """
        Simulate a user accessing a potentially slow endpoint.
        """
        try:
            response = self.client.get("/api/slow", name="GET /api/slow", timeout=10)
        except Exception as e:
            logger.error(f"Error accessing slow endpoint: {e}")


# Event handlers for load test lifecycle

@events.test_start.add_listener
def on_test_start(environment, **kwargs):
    """Called when the load test starts."""
    logger.info("=" * 60)
    logger.info("Load Test Started")
    logger.info(f"Target Host: {environment.host}")
    logger.info("=" * 60)


@events.test_stop.add_listener
def on_test_stop(environment, **kwargs):
    """Called when the load test stops."""
    logger.info("=" * 60)
    logger.info("Load Test Completed")
    logger.info("=" * 60)


@events.request.add_listener
def on_request(request_type, name, response_time, response_length, response, context, **kwargs):
    """
    Called after each request is completed.
    You can use this to log or process individual request metrics.
    """
    if response.status_code >= 400:
        logger.warning(
            f"[{response.status_code}] {request_type} {name} - "
            f"Response time: {response_time}ms"
        )
