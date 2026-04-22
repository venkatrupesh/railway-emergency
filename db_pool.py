import sqlite3
from contextlib import contextmanager
import threading

class DatabasePool:
    def __init__(self, db_path='emergency_reports.db', max_connections=10):
        self.db_path = db_path
        self.max_connections = max_connections
        self._local = threading.local()
    
    @contextmanager
    def get_connection(self):
        """Get a database connection from the pool"""
        if not hasattr(self._local, 'conn') or self._local.conn is None:
            self._local.conn = sqlite3.connect(self.db_path, check_same_thread=False)
            self._local.conn.row_factory = sqlite3.Row
        
        try:
            yield self._local.conn
        except Exception:
            self._local.conn.rollback()
            raise
        else:
            self._local.conn.commit()

db_pool = DatabasePool()
