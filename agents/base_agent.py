from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from pydantic import BaseModel
import logging

class AgentConfig(BaseModel):
    name: str
    description: str
    api_key: Optional[str] = None
    max_retries: int = 3
    timeout: int = 30

class BaseFinancialAgent(ABC):
    def __init__(self, config: AgentConfig):
        self.config = config
        self.logger = logging.getLogger(self.__class__.__name__)
        
    @abstractmethod
    async def analyze(self, data: Dict[str, Any]) -> Dict[str, Any]:
        pass
    
    @abstractmethod
    def validate_input(self, data: Dict[str, Any]) -> bool:
        pass
    
    def log_activity(self, message: str, level: str = "info"):
        getattr(self.logger, level)(f"[{self.config.name}] {message}")