class Entry:
    def __init__(self, name, password, notes):
        self.name = name
        self.password = password
        self.notes = notes

class Vault:
    def __init__(self, entries):
        self.entries = entries

