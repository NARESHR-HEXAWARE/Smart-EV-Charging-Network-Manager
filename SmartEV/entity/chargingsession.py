class ChargingSession:
    def __init__(self, id=None, reservation_id=None, started_at=None, ended_at=None, energy=None, tariff=None):
        self._id = id
        self._reservation_id = reservation_id
        self._started_at = started_at
        self._ended_at = ended_at
        self._energy = energy
        self._tariff = tariff

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value):
        self._id = value

    @property
    def reservation_id(self):
        return self._reservation_id

    @reservation_id.setter
    def reservation_id(self, value):
        self._reservation_id = value

    @property
    def started_at(self):
        return self._started_at

    @started_at.setter
    def started_at(self, value):
        self._started_at = value

    @property
    def ended_at(self):
        return self._ended_at

    @ended_at.setter
    def ended_at(self, value):
        self._ended_at = value

    @property
    def energy(self):
        return self._energy

    @energy.setter
    def energy(self, value):
        self._energy = value

    @property
    def tariff(self):
        return self._tariff

    @tariff.setter
    def tariff(self, value):
        self._tariff = value
