import Pyro4

# Connect to services
greeting = Pyro4.Proxy("PYRONAME:example.greeting")
calculator = Pyro4.Proxy("PYRONAME:example.calculator")
student = Pyro4.Proxy("PYRONAME:example.student")
report = Pyro4.Proxy("PYRONAME:example.report")
counter = Pyro4.Proxy("PYRONAME:example.counter")

# Call methods
print(greeting.greet())
print("15 + 10 =", calculator.add(15, 10))
print("15-10 =", calculator.subtract(15, 10))

# Handle divide by zero
try:
    print("10 / 2 =", calculator.divide(10, 2))
    print("0 / 10 =", calculator.divide(0, 10))
    #print(f"calling an adhoc method {calculator.callSTh()}")
except Exception as e:
    print("Error:", e)

# Call a non-existent method
try:
    print(calculator.multiply(5, 2))
except Exception as e:
    print("Client Error:", e)
print(student.getStudent())

##counter service
print("Incrementing...")
for i in range(5):
    print("Count =", counter.increment())
print("Final Count =", counter.getCount())

#authentication
uri = "PYRONAME:example.counter"
proxy = Pyro4.Proxy(uri)
# Send credentials
proxy._pyroHandshake = {"username": "admin", "password": "1234"}

print("Count =", proxy.getCount())


# print("Requesting report...")
# result = report.generateReport()   # waits 10 seconds
# print(result)

### async calls.
print("Async calls...........")
Pyro4.asyncproxy(report, asynchronous=True)

print("Request sent...")

result = report.generateReport()

print("Performing other work...")

# Get result later
print(result.value)

