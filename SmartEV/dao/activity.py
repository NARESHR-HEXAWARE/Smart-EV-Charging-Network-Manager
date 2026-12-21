from datetime import datetime, timezone
from util.connection import MongoConnection
class ActivityLog:
    def __init__(self, collection=None):
        self.collection=collection if collection is not None else MongoConnection.database()['activity_log']
    def write(self, operation, record_id, actor, details):
        self.collection.insert_one(dict(operation=operation,record_id=record_id,actor=actor, timestamp=datetime.now(timezone.utc),details=details))
    def find(self, record_id=None, start=None, end=None):
        q={}
        if record_id is not None: q['record_id']=record_id
        if start is not None or end is not None:
            q['timestamp']={}
            if start is not None: q['timestamp']['$gte']=start
            if end is not None: q['timestamp']['$lt']=end
        return list(self.collection.find(q,{'_id':0}).sort('timestamp',-1))
    def counts(self):
        return list(self.collection.aggregate([{'$group':{'_id':'$operation','count':{'$sum':1}}},{'$sort':{'_id':1}}]))
