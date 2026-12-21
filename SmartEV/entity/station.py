class Station:
    def __init__(self, id=None, name=None, city=None):
        self._id = id
        self._name = name
        self._city = city

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value):
        self._id = value

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @property
    def city(self):
        return self._city

    @city.setter
    def city(self, value):
        self._city = value
