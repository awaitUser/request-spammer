"""
Advanced Load Testing Scenarios

This file contains more sophisticated test scenarios for different use cases.
Import and extend LoadTestUser from here to customize behavior.
"""

from locust import HttpUser, task, between, events
import random
import logging

logger = logging.getLogger(__name__)


class APILoadTestUser(HttpUser):
    """
    Load test for REST API endpoints.
    Tests CRUD operations with realistic data patterns.
    """
    
    wait_time = between(0.5, 2)
    user_counter = 0
    
    def on_start(self):
        """Called when a user starts."""
        APILoadTestUser.user_counter += 1
        self.user_id = APILoadTestUser.user_counter
    
    @task(3)
    def read_list(self):
        """GET request to retrieve list of resources."""
        try:
            self.client.get("/api/items", name="GET /api/items")
        except Exception as e:
            logger.error(f"Error reading list: {e}")
    
    @task(2)
    def read_detail(self):
        """GET request to retrieve a specific resource."""
        item_id = random.randint(1, 100)
        try:
            self.client.get(
                f"/api/items/{item_id}",
                name="GET /api/items/[id]"
            )
        except Exception as e:
            logger.error(f"Error reading detail: {e}")
    
    @task(1)
    def create_item(self):
        """POST request to create a new resource."""
        try:
            self.client.post(
                "/api/items",
                json={
                    "title": f"Item from user {self.user_id}",
                    "description": "Test item",
                    "value": random.randint(1, 1000)
                },
                name="POST /api/items"
            )
        except Exception as e:
            logger.error(f"Error creating item: {e}")
    
    @task(1)
    def update_item(self):
        """PUT request to update a resource."""
        item_id = random.randint(1, 100)
        try:
            self.client.put(
                f"/api/items/{item_id}",
                json={"title": f"Updated item {item_id}"},
                name="PUT /api/items/[id]"
            )
        except Exception as e:
            logger.error(f"Error updating item: {e}")


class WebsiteLoadTestUser(HttpUser):
    """
    Load test for a website with multiple pages and resources.
    Simulates realistic user browsing patterns.
    """
    
    wait_time = between(1, 5)
    
    @task(5)
    def index(self):
        """Visit homepage."""
        try:
            self.client.get("/", name="GET /")
        except Exception as e:
            logger.error(f"Error loading homepage: {e}")
    
    @task(3)
    def browse_products(self):
        """Browse product pages."""
        page = random.randint(1, 10)
        try:
            self.client.get(
                f"/products?page={page}",
                name="GET /products"
            )
        except Exception as e:
            logger.error(f"Error browsing products: {e}")
    
    @task(2)
    def view_product(self):
        """View individual product."""
        product_id = random.randint(1, 1000)
        try:
            self.client.get(
                f"/product/{product_id}",
                name="GET /product/[id]"
            )
        except Exception as e:
            logger.error(f"Error viewing product: {e}")
    
    @task(1)
    def search(self):
        """Perform search."""
        queries = ["laptop", "phone", "tablet", "camera", "headphones"]
        query = random.choice(queries)
        try:
            self.client.get(
                f"/search?q={query}",
                name="GET /search"
            )
        except Exception as e:
            logger.error(f"Error searching: {e}")


class HighStressUser(HttpUser):
    """
    Aggressive load test with minimal wait time.
    Use this to find breaking points in your system.
    """
    
    wait_time = between(0, 0.5)  # Very aggressive
    
    @task
    def hammer_endpoint(self):
        """Rapid-fire requests to a single endpoint."""
        try:
            self.client.get("/api/health", name="GET /api/health")
        except Exception as e:
            logger.error(f"Error in stress test: {e}")


class MixedOperationsUser(HttpUser):
    """
    Balanced user simulating realistic mixed workload.
    Combines read and write operations with realistic patterns.
    """
    
    wait_time = between(1, 3)
    
    @task(70)
    def read_operations(self):
        """70% read operations."""
        endpoints = ["/api/users", "/api/posts", "/api/comments"]
        endpoint = random.choice(endpoints)
        try:
            self.client.get(endpoint, name=f"GET {endpoint}")
        except Exception as e:
            logger.error(f"Error in read operation: {e}")
    
    @task(20)
    def write_operations(self):
        """20% write operations."""
        try:
            self.client.post(
                "/api/posts",
                json={"content": "Test post", "user_id": random.randint(1, 100)},
                name="POST /api/posts"
            )
        except Exception as e:
            logger.error(f"Error in write operation: {e}")
    
    @task(10)
    def delete_operations(self):
        """10% delete operations."""
        item_id = random.randint(1, 100)
        try:
            self.client.delete(
                f"/api/posts/{item_id}",
                name="DELETE /api/posts/[id]"
            )
        except Exception as e:
            logger.error(f"Error in delete operation: {e}")
