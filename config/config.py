import os
from typing import Dict, Any
from pydantic import BaseSettings

class Settings(BaseSettings):
    # API Keys
    openai_api_key: str = ""
    anthropic_api_key: str = ""
    alpha_vantage_api_key: str = ""
    fred_api_key: str = ""
    
    # Database
    database_url: str = "sqlite:///financial_agents.db"
    
    # Logging
    log_level: str = "INFO"
    log_file: str = "logs/financial_agents.log"
    
    # Default settings
    default_risk_free_rate: float = 0.02
    default_trading_days: int = 252
    default_confidence_level: float = 0.95
    
    # Cache settings
    enable_cache: bool = True
    cache_expiry_hours: int = 24
    
    # Agent settings
    max_retries: int = 3
    timeout_seconds: int = 30
    
    class Config:
        env_file = ".env"
        case_sensitive = False

# Global settings instance
settings = Settings()

# Configuration for different agent types
AGENT_CONFIGS = {
    "portfolio_advisor": {
        "name": "Portfolio Advisor",
        "description": "Provides investment recommendations and portfolio optimization",
        "risk_tolerance_levels": ["conservative", "moderate", "aggressive"],
        "default_rebalance_threshold": 0.05
    },
    "risk_analyzer": {
        "name": "Risk Analyzer",
        "description": "Assesses financial risks and market volatility",
        "risk_metrics": ["volatility", "var", "max_drawdown", "beta", "sharpe_ratio"],
        "confidence_levels": [0.90, 0.95, 0.99]
    },
    "market_researcher": {
        "name": "Market Researcher",
        "description": "Analyzes market trends and economic indicators",
        "data_sources": ["yfinance", "fred", "alpha_vantage"],
        "analysis_periods": ["1d", "1w", "1m", "3m", "6m", "1y", "2y", "5y"]
    }
}

# Risk tolerance profiles
RISK_PROFILES = {
    "conservative": {
        "stocks": {"min": 0.2, "max": 0.4, "target": 0.3},
        "bonds": {"min": 0.5, "max": 0.7, "target": 0.6},
        "cash": {"min": 0.05, "max": 0.15, "target": 0.1},
        "max_drawdown_tolerance": 0.10
    },
    "moderate": {
        "stocks": {"min": 0.5, "max": 0.7, "target": 0.6},
        "bonds": {"min": 0.2, "max": 0.4, "target": 0.3},
        "cash": {"min": 0.05, "max": 0.15, "target": 0.1},
        "max_drawdown_tolerance": 0.20
    },
    "aggressive": {
        "stocks": {"min": 0.7, "max": 0.9, "target": 0.8},
        "bonds": {"min": 0.1, "max": 0.25, "target": 0.15},
        "cash": {"min": 0.02, "max": 0.08, "target": 0.05},
        "max_drawdown_tolerance": 0.30
    }
}