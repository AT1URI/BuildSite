"""Environment configuration profile manager."""
import os
from dataclasses import dataclass
from typing import Optional

@dataclass
class ProfileConfig:
    env_name: str
    debug: bool
    api_endpoint: str
    timeout_sec: int = 30

    @classmethod
    def load_from_env(cls, default_env: str = "production") -> "ProfileConfig":
        raw_env = os.environ.get("BUILDSITE_ENV", default_env).strip().lower()
        env = raw_env or default_env.strip().lower()
        debug = os.environ.get("BUILDSITE_DEBUG", "").strip().lower() in ("1", "true", "yes")
        raw_endpoint = os.environ.get("BUILDSITE_API_ENDPOINT", "").strip()
        endpoint = raw_endpoint or "https://api.buildsite.local"
        raw_timeout = os.environ.get("BUILDSITE_TIMEOUT_SEC", "").strip()
        try:
            parsed_timeout = int(raw_timeout) if raw_timeout else 30
        except ValueError:
            parsed_timeout = 30
        timeout_sec = parsed_timeout if parsed_timeout > 0 else 30
        return cls(env_name=env, debug=debug, api_endpoint=endpoint, timeout_sec=timeout_sec)
