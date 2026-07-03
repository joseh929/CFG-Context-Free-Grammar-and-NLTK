import Pyro4
import time
import os

##authentication
def validateLogin(conn, data,annotations):
    username = data.get("username")
    password = data.get("password")
    if username == "admin" and password == "1234":
        return True
    return False
Pyro4.Daemon.validateHandshake = validateLogin

# Greeting Service
@Pyro4.expose
class GreetingService:
    def greet(self):
        return "Hello Student"

##Calculator Service
@Pyro4.expose
class CalculatorService:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero!")
        return a / b
# Student Service
@Pyro4.expose
class StudentService:
    def getStudent(self):
        return "Student Name: Alice"

@Pyro4.expose
class ReportService:
    def generateReport(self):
        print("Generating report...")
        time.sleep(10)  # simulate long task
        return "Report generated successfully."

@Pyro4.expose
class CounterService:
    def __init__(self):
        self.file = "counter.txt"
        self.count = self.load()

    def load(self):
        if os.path.exists(self.file):
            with open(self.file, "r") as f:
                return int(f.read())
        return 0

    def save(self):
        with open(self.file, "w") as f:
            f.write(str(self.count))

    def increment(self):
        self.count += 1
        self.save()
        return self.count

    def getCount(self):
        return self.count


# Start Pyro daemon
daemon = Pyro4.Daemon()
ns = Pyro4.locateNS()

# Register all services
uri1 = daemon.register(GreetingService)
ns.register("example.greeting", uri1)

uri2 = daemon.register(CalculatorService)
ns.register("example.calculator", uri2)

uri3 = daemon.register(StudentService)
ns.register("example.student", uri3)

uri4 = daemon.register(ReportService)
ns.register("example.report", uri4)
uri5 = daemon.register(CounterService)
ns.register("example.counter", uri5)

print("Server with multiple services is ready...")

### async calls




daemon.requestLoop()

