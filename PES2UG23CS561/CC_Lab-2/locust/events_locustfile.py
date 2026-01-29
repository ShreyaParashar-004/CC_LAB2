# from locust import HttpUser, task, between

# class EventsUser(HttpUser):
#     wait_time = between(1, 2)

#     @task
#     def view_events(self):
#         self.client.get("/events?user=locust_user")
from locust import HttpUser, TaskSet, task, between

class EventTasks(TaskSet):

    def on_start(self):
        # cache the URL once per user
        self.endpoint = "/events?user=locust_user"

    @task
    def view_events(self):
        self.client.get(self.endpoint, name="/events")

class EventsUser(HttpUser):
    wait_time = between(1, 2)
    tasks = [EventTasks]
