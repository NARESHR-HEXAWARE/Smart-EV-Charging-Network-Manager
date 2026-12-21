from configparser import ConfigParser
from pathlib import Path

class PropertyReader:
    @staticmethod
    def read():
        c=ConfigParser(interpolation=None)
        if not c.read(Path(__file__).resolve().parents[1]/'config.ini'):
            raise RuntimeError('Missing config.ini')
        return c
    @staticmethod
    @staticmethod
    def connection_string():
        s = PropertyReader.read()['sql']

        return (
            f"DRIVER={{{s['driver']}}};"
            f"SERVER={s['hostname']};"
            f"DATABASE={s['database']};"
            "Trusted_Connection=yes;"
            "Encrypt=yes;"
            "TrustServerCertificate=yes;"
        )
class DBConnection:
    connection=None
    @staticmethod
    def get_connection():
        import pyodbc
        if DBConnection.connection is None:
            DBConnection.connection=pyodbc.connect(PropertyReader.connection_string(),autocommit=False)
        return DBConnection.connection
    @staticmethod
    def close():
        if DBConnection.connection is not None:
            DBConnection.connection.close()
            DBConnection.connection=None

class MongoConnection:
    client=None
    @staticmethod
    def database():
        from pymongo import MongoClient
        s=PropertyReader.read()['mongo']
        if MongoConnection.client is None:
            MongoConnection.client=MongoClient(s['uri'],serverSelectionTimeoutMS=3000)
        return MongoConnection.client[s['database']]
    @staticmethod
    def close():
        if MongoConnection.client is not None:
            MongoConnection.client.close()
            MongoConnection.client=None
