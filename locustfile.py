from locust import HttpUser, task, between
import random
import string


class ApiUser(HttpUser):
    wait_time = between(0.5, 1)

    def generate_random_keyword(self):
        return "term_" + ''.join(random.choices(string.ascii_lowercase, k=8))

    @task
    def fetch_all_terms(self):
        self.client.get("/terms")

    @task
    def fetch_single_term(self):
        self.client.get("/terms/Honeypot")

    @task
    def create_new_term(self):
        keyword = self.generate_random_keyword()
        payload = {
            "keyword": keyword,
            "description": "Created by Locust"
        }
        self.client.post("/terms", json=payload)

    @task
    def update_existing_term(self):
        payload = {
            "description": "Updated by Locust"
        }
        self.client.put("/terms/Honeypot", json=payload)
