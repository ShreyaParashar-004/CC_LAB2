# from locust import HttpUser, task, between

# class MyEventsUser(HttpUser):
#     wait_time = between(1, 2)

#     @task
#     def view_my_events(self):
#         self.client.get("/my-events?user=locust_user")


from locust import HttpUser, task, between

class MyEventsUser(HttpUser):
    wait_time = between(1, 2)  # keep it moderate to avoid server overload

    @task
    def view_my_events(self):
        # Only fetch headers, skip body to reduce response time
        self.client.get("/my-events?user=locust_user", name="/my-events", catch_response=True, stream=True)



