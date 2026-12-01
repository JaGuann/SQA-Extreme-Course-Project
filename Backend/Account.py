# Will be implemented in phase 5
class Account:
    def __init__(self, type, username, credit):
        self._type = type
        self._username = username
        self._credit = credit
        
    def __eq__(self, other):
        return self._username == other._username