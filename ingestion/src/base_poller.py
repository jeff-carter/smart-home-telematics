import os
from abc import ABC, abstractmethod

class BasePoller(ABC):
    """Abstract Base Class providing core infrastructure to all sub-pollers."""
    
    def __init__(self):
        # Centralized secret handling
        self.db_url = os.getenv("PI_DATABASE_URL")
        self.api_timeout = 30
        
    def connect_db(self):
        print(f"Opening a secure connection pool to: {self.db_url}")
        # In real life, instantiate your SQLAlchemy or async PG session here
        pass

    @abstractmethod
    def fetch_and_store(self):
        """Every specific poller must implement this exact logic loop."""
        pass
