class Charger:
    def __init__(self, id=None, station_id=None, connector_id=None, power_kw=None, tariff=None, status=None):
        self._id = id
        self._station_id = station_id
        self._connector_id = connector_id
        self._power_kw = power_kw
        self._tariff = tariff
        self._status = status

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value):
        self._id = value

    @property
    def station_id(self):
        return self._station_id

    @station_id.setter
    def station_id(self, value):
        self._station_id = value

    @property
    def connector_id(self):
        return self._connector_id

    @connector_id.setter
    def connector_id(self, value):
        self._connector_id = value

    @property
    def power_kw(self):
        return self._power_kw

    @power_kw.setter
    def power_kw(self, value):
        self._power_kw = value

    @property
    def tariff(self):
        return self._tariff

    @tariff.setter
    def tariff(self, value):
        self._tariff = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value
