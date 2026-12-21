class Vehicle:
    def __init__(self, id=None, driver_id=None, plate=None):
        self._id = id
        self._driver_id = driver_id
        self._plate = plate

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value):
        self._id = value

    @property
    def driver_id(self):
        return self._driver_id

    @driver_id.setter
    def driver_id(self, value):
        self._driver_id = value

    @property
    def plate(self):
        return self._plate

    @plate.setter
    def plate(self, value):
        self._plate = value
