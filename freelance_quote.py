# Lesson 420 exercise: freelance quote calculator with real sellable services.
def quote(hours, hourly_rate, complexity=1.0, revisions=0):
    base = hours * hourly_rate * complexity
    revision_cost = revisions * hourly_rate * 0.5
    return round(base + revision_cost, 2)

def proposal(client, task, hours, hourly_rate):
    price = quote(hours, hourly_rate)
    return f"{client}: {task} — {hours}h at ${hourly_rate}/h = ${price} total."

services = [
    ("Fix a Python bug in your chess engine", 3, 25),
    ("Automate a spreadsheet task", 5, 30),
    ("Speed up a chess-engine evaluation", 8, 35),
    ("Build a small CLI tool you will actually use", 6, 30),
]

for task, hours, rate in services:
    print(proposal("Client", task, hours, rate))

print("Custom quote:", quote(6, 30, complexity=1.2, revisions=2))

# Verification of the lesson's original inputs (exerciseCheck):
assert quote(3, 25) == 75
assert quote(5, 30) == 150
assert quote(8, 35) == 280
assert quote(6, 30, complexity=1.2, revisions=2) == 246.0
print("Original-input checks passed: $75 / $150 / $280 / $246.0")
