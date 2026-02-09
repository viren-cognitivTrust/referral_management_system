import os
import yaml
from typing import Dict, Any

class ServiceConfig:
    def __init__(self):
        self.config: Dict[str, Any] = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        config_path = os.environ.get(
            'CONFIG_PATH', 
            './config/default_config.yaml'
        )
        
        try:
            with open(config_path, 'r') as f:
                return yaml.safe_load(f)
        except FileNotFoundError:
            # Fallback to minimal default config
            return {
                'database': {
                    'host': os.environ.get('DB_HOST', 'localhost'),
                    'port': os.environ.get('DB_PORT', 5432),
                    'name': os.environ.get('DB_NAME', 'referral_db'),
                },
                'service': {
                    'max_referrals_per_minute': 100,
                    'routing_timeout_seconds': 30
                }
            }

    def get(self, key: str, default=None):
        keys = key.split('.')
        value = self.config
        for k in keys:
            value = value.get(k, {})
        return value if value != {} else default

config = ServiceConfig()