class Environment:
    def __init__(self):
        self.variable_map = {}
        self.log = ""

    def add_variable(self, name, value):
        self.variable_map[name] = value

    def update_variable(self, name, value):
        self.variable_map[name] = value

    def get_variable(self, name):
        return self.variable_map[name]

    def add_to_log(self, message):
        self.log += message

    def get_log(self):
        return self.log
