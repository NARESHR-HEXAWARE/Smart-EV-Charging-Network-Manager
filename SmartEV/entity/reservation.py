class Reservation:
    def __init__(self, id=None, vehicle_id=None, charger_id=None, start_at=None, end_at=None, status=None):
        self._id = id
        self._vehicle_id = vehicle_id
        self._charger_id = charger_id
        self._start_at = start_at
        self._end_at = end_at
        self._status = status

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value):
        self._id = value

    @property
    def vehicle_id(self):
        return self._vehicle_id

    @vehicle_id.setter
    def vehicle_id(self, value):
        self._vehicle_id = value

    @property
    def charger_id(self):
        return self._charger_id

    @charger_id.setter
    def charger_id(self, value):
        self._charger_id = value

    @property
    def start_at(self):
        return self._start_at

    @start_at.setter
    def start_at(self, value):
        self._start_at = value

    @property
    def end_at(self):
        return self._end_at

    @end_at.setter
    def end_at(self, value):
        self._end_at = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value
