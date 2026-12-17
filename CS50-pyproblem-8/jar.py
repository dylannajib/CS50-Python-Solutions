class Jar:
    def __init__(self, capacity=12):
        self.how_many = 0
        if not isinstance(capacity, int) or int(capacity) < 0:
            raise ValueError("[ERR: Invalid capacity]")
        self._capacity = capacity

    def __str__(self):
        cookies = "🍪" * self.how_many
        return (cookies)    

    def deposit(self, n):
        self.how_many += n
        if self.how_many > self._capacity:
            self.how_many -= n
            raise ValueError("[ERR: Too many cookies]")

    def withdraw(self, n):
        self.how_many -= n
        if self.how_many < 0:
            self.how_many += n
            raise ValueError("[ERR: Too few cookies]")

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self.how_many

