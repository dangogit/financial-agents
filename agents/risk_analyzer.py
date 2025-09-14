from typing import Dict, Any, List
import pandas as pd
import numpy as np
from .base_agent import BaseFinancialAgent, AgentConfig

class RiskAnalyzer(BaseFinancialAgent):
    def __init__(self, config: AgentConfig):
        super().__init__(config)
        self.risk_metrics = ['volatility', 'var', 'max_drawdown', 'beta', 'sharpe_ratio']
    
    async def analyze(self, data: Dict[str, Any]) -> Dict[str, Any]:
        self.log_activity("Starting risk analysis")
        
        if not self.validate_input(data):
            raise ValueError("Invalid risk analysis data provided")
        
        returns = pd.Series(data.get('returns', []))
        benchmark_returns = pd.Series(data.get('benchmark_returns', []))
        
        risk_metrics = self._calculate_risk_metrics(returns, benchmark_returns)
        risk_level = self._assess_risk_level(risk_metrics)
        recommendations = self._generate_risk_recommendations(risk_metrics, risk_level)
        
        return {
            'risk_metrics': risk_metrics,
            'risk_level': risk_level,
            'recommendations': recommendations,
            'stress_test_scenarios': self._generate_stress_scenarios(returns)
        }
    
    def validate_input(self, data: Dict[str, Any]) -> bool:
        return 'returns' in data and len(data['returns']) > 0
    
    def _calculate_risk_metrics(self, returns: pd.Series, benchmark_returns: pd.Series = None) -> Dict[str, float]:
        metrics = {}
        
        # Volatility (annualized standard deviation)
        metrics['volatility'] = returns.std() * np.sqrt(252)
        
        # Value at Risk (95% confidence)
        metrics['var_95'] = np.percentile(returns, 5)
        metrics['var_99'] = np.percentile(returns, 1)
        
        # Maximum Drawdown
        cumulative_returns = (1 + returns).cumprod()
        rolling_max = cumulative_returns.cummax()
        drawdown = (cumulative_returns - rolling_max) / rolling_max
        metrics['max_drawdown'] = drawdown.min()
        
        # Sharpe Ratio (assuming risk-free rate of 0 for simplicity)
        metrics['sharpe_ratio'] = returns.mean() / returns.std() * np.sqrt(252) if returns.std() > 0 else 0
        
        # Beta (if benchmark provided)
        if benchmark_returns is not None and len(benchmark_returns) == len(returns):
            covariance = np.cov(returns, benchmark_returns)[0][1]
            benchmark_variance = np.var(benchmark_returns)
            metrics['beta'] = covariance / benchmark_variance if benchmark_variance > 0 else 1
        
        return metrics
    
    def _assess_risk_level(self, metrics: Dict[str, float]) -> str:
        volatility = metrics.get('volatility', 0)
        max_drawdown = abs(metrics.get('max_drawdown', 0))
        
        if volatility > 0.25 or max_drawdown > 0.3:
            return "High"
        elif volatility > 0.15 or max_drawdown > 0.15:
            return "Medium"
        else:
            return "Low"
    
    def _generate_risk_recommendations(self, metrics: Dict[str, float], risk_level: str) -> List[str]:
        recommendations = []
        
        if risk_level == "High":
            recommendations.extend([
                "Consider diversifying across asset classes",
                "Implement stop-loss strategies",
                "Reduce position sizes in volatile assets"
            ])
        elif risk_level == "Medium":
            recommendations.extend([
                "Monitor portfolio volatility regularly",
                "Consider hedging strategies for downside protection"
            ])
        else:
            recommendations.append("Current risk level is acceptable")
        
        # Sharpe ratio specific recommendations
        if metrics.get('sharpe_ratio', 0) < 1:
            recommendations.append("Consider improving risk-adjusted returns")
        
        return recommendations
    
    def _generate_stress_scenarios(self, returns: pd.Series) -> Dict[str, float]:
        return {
            'market_crash_20pct': self._calculate_scenario_impact(returns, -0.20),
            'market_crash_30pct': self._calculate_scenario_impact(returns, -0.30),
            'volatility_spike_2x': self._calculate_volatility_impact(returns, 2.0)
        }
    
    def _calculate_scenario_impact(self, returns: pd.Series, market_shock: float) -> float:
        # Simplified scenario impact calculation
        beta = 1.0  # Assume market beta for simplification
        expected_impact = beta * market_shock
        return expected_impact
    
    def _calculate_volatility_impact(self, returns: pd.Series, vol_multiplier: float) -> float:
        current_vol = returns.std()
        stressed_vol = current_vol * vol_multiplier
        return stressed_vol