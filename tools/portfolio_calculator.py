import pandas as pd
import numpy as np
from typing import Dict, List, Tuple
from datetime import datetime

class PortfolioCalculator:
    def __init__(self):
        self.risk_free_rate = 0.02  # 2% annual risk-free rate
    
    def calculate_portfolio_metrics(self, returns: pd.Series) -> Dict[str, float]:
        """Calculate comprehensive portfolio metrics"""
        if len(returns) == 0:
            return {}
        
        annual_return = returns.mean() * 252
        annual_volatility = returns.std() * np.sqrt(252)
        sharpe_ratio = (annual_return - self.risk_free_rate) / annual_volatility if annual_volatility > 0 else 0
        
        # Calculate max drawdown
        cumulative = (1 + returns).cumprod()
        rolling_max = cumulative.cummax()
        drawdown = (cumulative - rolling_max) / rolling_max
        max_drawdown = drawdown.min()
        
        # Calculate Value at Risk
        var_95 = np.percentile(returns, 5)
        var_99 = np.percentile(returns, 1)
        
        # Calculate Calmar ratio
        calmar_ratio = annual_return / abs(max_drawdown) if max_drawdown != 0 else 0
        
        return {
            'annual_return': annual_return,
            'annual_volatility': annual_volatility,
            'sharpe_ratio': sharpe_ratio,
            'max_drawdown': max_drawdown,
            'calmar_ratio': calmar_ratio,
            'var_95': var_95,
            'var_99': var_99,
            'total_return': cumulative.iloc[-1] - 1 if len(cumulative) > 0 else 0
        }
    
    def optimize_portfolio(self, expected_returns: np.array, cov_matrix: np.array, 
                          risk_tolerance: str = 'moderate') -> Dict[str, float]:
        """Simple portfolio optimization using mean-variance"""
        n_assets = len(expected_returns)
        
        # Risk tolerance mapping
        risk_aversion = {'conservative': 10, 'moderate': 5, 'aggressive': 2}
        gamma = risk_aversion.get(risk_tolerance, 5)
        
        # Simple optimization: maximize return - (gamma/2) * variance
        inv_cov = np.linalg.pinv(cov_matrix)
        ones = np.ones((n_assets, 1))
        
        # Calculate optimal weights
        numerator = np.dot(inv_cov, expected_returns.reshape(-1, 1))
        denominator = np.dot(ones.T, numerator)
        weights = numerator / denominator
        
        return weights.flatten()
    
    def calculate_correlation_matrix(self, returns_data: Dict[str, pd.Series]) -> pd.DataFrame:
        """Calculate correlation matrix for multiple assets"""
        df = pd.DataFrame(returns_data)
        return df.corr()
    
    def calculate_beta(self, asset_returns: pd.Series, market_returns: pd.Series) -> float:
        """Calculate beta coefficient"""
        if len(asset_returns) != len(market_returns):
            raise ValueError("Asset and market returns must have same length")
        
        covariance = np.cov(asset_returns, market_returns)[0][1]
        market_variance = np.var(market_returns)
        
        return covariance / market_variance if market_variance > 0 else 1
    
    def calculate_alpha(self, asset_returns: pd.Series, market_returns: pd.Series, 
                       risk_free_rate: float = None) -> float:
        """Calculate Jensen's alpha"""
        if risk_free_rate is None:
            risk_free_rate = self.risk_free_rate / 252  # Daily risk-free rate
        
        beta = self.calculate_beta(asset_returns, market_returns)
        asset_return = asset_returns.mean()
        market_return = market_returns.mean()
        
        expected_return = risk_free_rate + beta * (market_return - risk_free_rate)
        alpha = asset_return - expected_return
        
        return alpha * 252  # Annualized alpha
    
    def rebalance_portfolio(self, current_weights: Dict[str, float], 
                           target_weights: Dict[str, float],
                           portfolio_value: float) -> Dict[str, Dict[str, float]]:
        """Calculate rebalancing trades needed"""
        trades = {}
        
        for asset in target_weights:
            current_value = portfolio_value * current_weights.get(asset, 0)
            target_value = portfolio_value * target_weights[asset]
            trade_value = target_value - current_value
            
            trades[asset] = {
                'current_weight': current_weights.get(asset, 0),
                'target_weight': target_weights[asset],
                'current_value': current_value,
                'target_value': target_value,
                'trade_value': trade_value,
                'trade_type': 'buy' if trade_value > 0 else 'sell'
            }
        
        return trades
    
    def calculate_diversification_ratio(self, weights: np.array, volatilities: np.array, 
                                      correlation_matrix: np.array) -> float:
        """Calculate diversification ratio"""
        weighted_avg_vol = np.sum(weights * volatilities)
        portfolio_vol = np.sqrt(np.dot(weights, np.dot(correlation_matrix, weights)))
        
        return weighted_avg_vol / portfolio_vol if portfolio_vol > 0 else 0