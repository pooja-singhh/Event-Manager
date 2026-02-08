class Module:
    def __init__(self, name):
        self.name = name

    def handle_event(self, event_name):
        print(f"{self.name} handled the event: {event_name}")


class EventManager:
    def __init__(self):
        self.subscribers = {}

    def add_event(self, event_name):
        if event_name not in self.subscribers:
            self.subscribers[event_name] = []

    def subscribe(self, event_name, module):
        if event_name not in self.subscribers:
            print("Event does not exist.")
            return

        if module not in self.subscribers[event_name]:
            self.subscribers[event_name].append(module)
            print(f"{module.name} subscribed to {event_name}")

    def unsubscribe(self, event_name, module):
        if event_name in self.subscribers and module in self.subscribers[event_name]:
            self.subscribers[event_name].remove(module)
            print(f"{module.name} unsubscribed from {event_name}")
        else:
            print("Subscription not found.")

    def trigger_event(self, event_name):
        print(f"\nEvent Triggered: {event_name}")

        if event_name not in self.subscribers:
            print("Event does not exist.")
            return

        if not self.subscribers[event_name]:
            print("No modules registered for this event.")
            return

        for module in self.subscribers[event_name]:
            module.handle_event(event_name)


print("=== Event Manager Application ===")

manager = EventManager()

num_events = int(input("Enter number of events: "))
for i in range(num_events):
    event = input(f"Enter event {i + 1} name: ")
    manager.add_event(event)

num_modules = int(input("\nEnter number of modules: "))
modules = {}

for i in range(num_modules):
    name = input(f"Enter module {i + 1} name: ")
    modules[name] = Module(name)

print("\n--- Module Subscription ---")
for module in modules.values():
    count = int(input(f"How many events should {module.name} subscribe to? "))
    for _ in range(count):
        event_name = input("Enter event name: ")
        manager.subscribe(event_name, module)

while True:
    print("\n1. Trigger Event")
    print("2. Unsubscribe Module from Event")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        event_name = input("Enter event name to trigger: ")
        manager.trigger_event(event_name)

    elif choice == "2":
        module_name = input("Enter module name: ")
        event_name = input("Enter event name: ")

        if module_name in modules:
            manager.unsubscribe(event_name, modules[module_name])
        else:
            print("Module not found.")

    elif choice == "3":
        print("Exiting Event Manager.")
        break

    else:
        print("Invalid choice.")
