import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv


load_dotenv()

DB_CONFIG = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'port': int(os.environ.get('DB_PORT', 3306)),
    'user': os.environ['DB_USER'],
    'password': os.environ['DB_PASSWORD'],
    'database': os.environ['DB_NAME']
}


class DatabaseConnection:
    """ Gère la connexion à la base de données - Singleton """

    _instance = None
    _connection = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def connect(self):
        if self._connection is None or not self._connection.is_connected():
            try:
                self._connection = mysql.connector.connect(**DB_CONFIG)
            except Error as e:
                raise ConnectionError(f'Echec de la connexion à la base de données : {e}')
    
    def disconnect(self):
        if self._connection and self._connection.is_connected():
            self._connection.close()
            self._connection = None
    
    @property
    def connection(self) -> mysql.connector.MySQLConnection:
        self.connect()
        return self._connection # type: ignore
    
    def cursor(self):
        return self.connection.cursor()
    
    def commit(self):
        return self.connection.commit()
    
    def rollback(self):
        return self.connection.rollback()


db = DatabaseConnection()