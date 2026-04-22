import concurrent.futures
import time

class ThreadPoolExecutor:
    def __init__(self, max_workers):
        self.max_workers = max_workers
        self.worker_count = 0
        self.task_queue = []

    def submit(self, task):
        self.task_queue.append(task)

    def execute(self):
        with concurrent.futures.ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = []
            for task in self.task_queue:
                futures.append(executor.submit(task))
            for future in concurrent.futures.as_completed(futures):
                future.result()

def worker(thread_id):
    print(f"Thread {thread_id} started")
    time.sleep(1)
    print(f"Thread {thread_id} finished")

def main():
    executor = ThreadPoolExecutor(5)
    for i in range(10):
        executor.submit(lambda thread_id=i: worker(thread_id))
    executor.execute()

if __name__ == "__main__":
    main()

class Task:
    def __init__(self, name):
        self.name = name

    def execute(self):
        print(f"Task {self.name} started")
        time.sleep(1)
        print(f"Task {self.name} finished")

def task_executor(task):
    task.execute()

def main2():
    executor = ThreadPoolExecutor(5)
    tasks = [Task(f"Task {i}") for i in range(10)]
    for task in tasks:
        executor.submit(lambda task=task: task_executor(task))
    executor.execute()

if __name__ == "__main__":
    main2()

class ThreadPoolExecutor2:
    def __init__(self, max_workers):
        self.max_workers = max_workers
        self.worker_count = 0
        self.task_queue = []

    def submit(self, task):
        self.task_queue.append(task)

    def execute(self):
        with concurrent.futures.ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = []
            for task in self.task_queue:
                futures.append(executor.submit(task))
            for future in concurrent.futures.as_completed(futures):
                future.result()

def worker2(thread_id):
    print(f"Thread {thread_id} started")
    time.sleep(1)
    print(f"Thread {thread_id} finished")

def main3():
    executor = ThreadPoolExecutor2(5)
    for i in range(10):
        executor.submit(lambda thread_id=i: worker2(thread_id))
    executor.execute()

if __name__ == "__main__":
    main3()