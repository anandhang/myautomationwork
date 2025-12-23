import os
import yaml
from pathlib import Path
from typing import Dict, Any, Optional
from pydantic import BaseModel

class Config(BaseModel):
    base_url: str
    browser: str = "chromium"
    headless: bool = True
    db_url: Optional[str] = None
    timeout: int = 30000

class ConfigLoader:
    _instance = None
    _config: Optional[Config] = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ConfigLoader, cls).__new__(cls)
        return cls._instance

    @classmethod
    def load_config(cls, env: str = "dev") -> Config:
        if cls._config is None:
            config_path = Path(__file__).parent.parent / "configs" / f"{env}.yaml"
            if not config_path.exists():
                raise FileNotFoundError(f"Config file not found: {config_path}")
            
            with open(config_path, "r") as f:
                data = yaml.safe_load(f)
            
            cls._config = Config(**data)
        
        return cls._config

config_loader = ConfigLoader()
