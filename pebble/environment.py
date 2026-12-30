class Environment:
    def __init__(self):
        self.variable_map = {}

    def add_variable(self, name, value):
        self.variable_map[name] = value

    def update_variable(self, name, value):
        self.variable_map[name] = value

    def get_variable(self, name):
        return self.variable_map[name]
