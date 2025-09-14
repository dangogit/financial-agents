import yfinance as yf
import pandas as pd
from typing import Dict, List, Optional
import requests
from datetime import datetime, timedelta

class FinancialDataFetcher:
    def __init__(self, api_keys: Optional[Dict[str, str]] = None):
        self.api_keys = api_keys or {}
    
    def get_stock_data(self, symbols: List[str], period: str = "1y") -> Dict[str, pd.DataFrame]:
        """Fetch stock data for given symbols using yfinance"""
        data = {}
        
        for symbol in symbols:
            try:
                ticker = yf.Ticker(symbol)
                hist = ticker.history(period=period)
                data[symbol] = hist
            except Exception as e:
                print(f"Error fetching data for {symbol}: {e}")
                data[symbol] = pd.DataFrame()
        
        return data
    
    def get_stock_info(self, symbol: str) -> Dict:
        """Get detailed stock information"""
        try:
            ticker = yf.Ticker(symbol)
            return ticker.info
        except Exception as e:
            print(f"Error fetching info for {symbol}: {e}")
            return {}
    
    def get_financial_statements(self, symbol: str) -> Dict[str, pd.DataFrame]:
        """Fetch financial statements for a stock"""
        try:
            ticker = yf.Ticker(symbol)
            return {
                'income_statement': ticker.financials,
                'balance_sheet': ticker.balance_sheet,
                'cash_flow': ticker.cashflow
            }
        except Exception as e:
            print(f"Error fetching financial statements for {symbol}: {e}")
            return {}
    
    def get_market_indices(self, period: str = "1y") -> Dict[str, pd.DataFrame]:
        """Fetch major market indices"""
        indices = {
            'SP500': '^GSPC',
            'NASDAQ': '^IXIC',
            'DOW': '^DJI',
            'VIX': '^VIX'
        }
        
        return self.get_stock_data(list(indices.values()), period)
    
    def calculate_returns(self, price_data: pd.DataFrame, column: str = 'Close') -> pd.Series:
        """Calculate daily returns from price data"""
        if column not in price_data.columns:
            raise ValueError(f"Column {column} not found in data")
        
        return price_data[column].pct_change().dropna()
    
    def get_economic_indicators(self) -> Dict[str, float]:
        """Placeholder for economic indicators - would integrate with FRED API"""
        # This would typically fetch from FRED, Bloomberg, etc.
        return {
            'fed_rate': 5.25,  # Placeholder values
            'inflation_rate': 3.1,
            'unemployment_rate': 3.9,
            'gdp_growth': 2.1
        }