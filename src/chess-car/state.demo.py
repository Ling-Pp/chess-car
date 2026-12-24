class StateMachine:
    transitions = {
        ("SEARCH", "piece_found"): "APPROACH",
        ("APPROACH", "arrived"): "ALIGN",
        ("ALIGN", "aligned"): "PUSH",
        ("PUSH", "pushed"): "RETREAT",
    }

    def __init__(self):
        self.state = "SEARCH"

    def go(self, event):
        key = (self.state, event)
        self.state = self.transitions.get(key, self.state)
        print(event, "→", self.state)

machine = StateMachine()
print(machine.state)
for event in ["piece_found", "arrived", "aligned", "pushed"]:
    machine.go(event)
