from typing import Dict, Any, List
import pandas as pd
import numpy as np
from .base_agent import BaseFinancialAgent, AgentConfig

class PortfolioAdvisor(BaseFinancialAgent):
    def __init__(self, config: AgentConfig):
        super().__init__(config)
        self.risk_tolerance_weights = {
            'conservative': {'stocks': 0.3, 'bonds': 0.6, 'cash': 0.1},
            'moderate': {'stocks': 0.6, 'bonds': 0.3, 'cash': 0.1},
            'aggressive': {'stocks': 0.8, 'bonds': 0.15, 'cash': 0.05}
        }
    
    async def analyze(self, data: Dict[str, Any]) -> Dict[str, Any]:
        self.log_activity("Starting portfolio analysis")
        
        if not self.validate_input(data):
            raise ValueError("Invalid portfolio data provided")
        
        portfolio = data.get('holdings', {})
        risk_tolerance = data.get('risk_tolerance', 'moderate')
        investment_amount = data.get('investment_amount', 0)
        
        current_allocation = self._calculate_current_allocation(portfolio)
        target_allocation = self.risk_tolerance_weights[risk_tolerance]
        recommendations = self._generate_recommendations(
            current_allocation, target_allocation, investment_amount
        )
        
        return {
            'current_allocation': current_allocation,
            'target_allocation': target_allocation,
            'recommendations': recommendations,
            'rebalancing_needed': self._needs_rebalancing(current_allocation, target_allocation),
            'risk_score': self._calculate_risk_score(current_allocation)
        }
    
    def validate_input(self, data: Dict[str, Any]) -> bool:
        required_fields = ['holdings', 'risk_tolerance']
        return all(field in data for field in required_fields)
    
    def _calculate_current_allocation(self, holdings: Dict[str, float]) -> Dict[str, float]:
        total_value = sum(holdings.values())
        if total_value == 0:
            return {'stocks': 0, 'bonds': 0, 'cash': 0}
        
        allocation = {}
        for asset_type in ['stocks', 'bonds', 'cash']:
            allocation[asset_type] = holdings.get(asset_type, 0) / total_value
        
        return allocation
    
    def _generate_recommendations(self, current: Dict[str, float], target: Dict[str, float], amount: float) -> List[str]:
        recommendations = []
        
        for asset_type in target:
            current_pct = current.get(asset_type, 0)
            target_pct = target[asset_type]
            diff = target_pct - current_pct
            
            if abs(diff) > 0.05:  # 5% threshold
                action = "increase" if diff > 0 else "decrease"
                recommendations.append(
                    f"{action.capitalize()} {asset_type} allocation by {abs(diff)*100:.1f}%"
                )
        
        return recommendations
    
    def _needs_rebalancing(self, current: Dict[str, float], target: Dict[str, float]) -> bool:
        return any(abs(current.get(k, 0) - v) > 0.05 for k, v in target.items())
    
    def _calculate_risk_score(self, allocation: Dict[str, float]) -> float:
        risk_weights = {'stocks': 0.8, 'bonds': 0.3, 'cash': 0.0}
        return sum(allocation.get(asset, 0) * weight for asset, weight in risk_weights.items())