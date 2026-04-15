import random

def generate_user():
    names = ["Ana", "Luis", "Carlos", "Maria"]
    jobs = ["QA", "Developer", "Tester"]

    return {
        "name": random.choice(names),
        "job": random.choice(jobs)
    }
