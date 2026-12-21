class Invoice:
    def __init__(self, id=None, session_id=None, amount=None, issued_at=None):
        self._id = id
        self._session_id = session_id
        self._amount = amount
        self._issued_at = issued_at

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value):
        self._id = value

    @property
    def session_id(self):
        return self._session_id

    @session_id.setter
    def session_id(self, value):
        self._session_id = value

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        self._amount = value

    @property
    def issued_at(self):
        return self._issued_at

    @issued_at.setter
    def issued_at(self, value):
        self._issued_at = value
