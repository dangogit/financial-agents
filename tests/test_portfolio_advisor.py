import pytest
import sys
import os

# Add the parent directory to the path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.portfolio_advisor import PortfolioAdvisor
from agents.base_agent import AgentConfig

@pytest.fixture
def portfolio_advisor():
    config = AgentConfig(
        name="Test Portfolio Advisor",
        description="Test agent for portfolio optimization"
    )
    return PortfolioAdvisor(config)

@pytest.fixture
def sample_portfolio_data():
    return {
        'holdings': {
            'stocks': 60000,
            'bonds': 30000,
            'cash': 10000
        },
        'risk_tolerance': 'moderate',
        'investment_amount': 100000
    }

class TestPortfolioAdvisor:
    
    def test_validate_input_valid(self, portfolio_advisor, sample_portfolio_data):
        assert portfolio_advisor.validate_input(sample_portfolio_data) is True
    
    def test_validate_input_invalid(self, portfolio_advisor):
        invalid_data = {'holdings': {}}  # Missing risk_tolerance
        assert portfolio_advisor.validate_input(invalid_data) is False
    
    def test_calculate_current_allocation(self, portfolio_advisor):
        holdings = {'stocks': 60000, 'bonds': 30000, 'cash': 10000}
        allocation = portfolio_advisor._calculate_current_allocation(holdings)
        
        assert allocation['stocks'] == 0.6
        assert allocation['bonds'] == 0.3
        assert allocation['cash'] == 0.1
    
    def test_calculate_current_allocation_empty(self, portfolio_advisor):
        holdings = {}
        allocation = portfolio_advisor._calculate_current_allocation(holdings)
        
        assert allocation['stocks'] == 0
        assert allocation['bonds'] == 0
        assert allocation['cash'] == 0
    
    def test_needs_rebalancing_true(self, portfolio_advisor):
        current = {'stocks': 0.8, 'bonds': 0.1, 'cash': 0.1}
        target = {'stocks': 0.6, 'bonds': 0.3, 'cash': 0.1}
        
        assert portfolio_advisor._needs_rebalancing(current, target) is True
    
    def test_needs_rebalancing_false(self, portfolio_advisor):
        current = {'stocks': 0.58, 'bonds': 0.32, 'cash': 0.1}
        target = {'stocks': 0.6, 'bonds': 0.3, 'cash': 0.1}
        
        assert portfolio_advisor._needs_rebalancing(current, target) is False
    
    def test_calculate_risk_score(self, portfolio_advisor):
        allocation = {'stocks': 0.6, 'bonds': 0.3, 'cash': 0.1}
        risk_score = portfolio_advisor._calculate_risk_score(allocation)
        
        expected_score = 0.6 * 0.8 + 0.3 * 0.3 + 0.1 * 0.0
        assert risk_score == expected_score
    
    @pytest.mark.asyncio
    async def test_analyze_moderate_risk(self, portfolio_advisor, sample_portfolio_data):
        result = await portfolio_advisor.analyze(sample_portfolio_data)
        
        assert 'current_allocation' in result
        assert 'target_allocation' in result
        assert 'recommendations' in result
        assert 'rebalancing_needed' in result
        assert 'risk_score' in result
        
        # Check target allocation for moderate risk
        assert result['target_allocation']['stocks'] == 0.6
        assert result['target_allocation']['bonds'] == 0.3
        assert result['target_allocation']['cash'] == 0.1
    
    @pytest.mark.asyncio
    async def test_analyze_conservative_risk(self, portfolio_advisor):
        data = {
            'holdings': {'stocks': 30000, 'bonds': 60000, 'cash': 10000},
            'risk_tolerance': 'conservative',
            'investment_amount': 100000
        }
        
        result = await portfolio_advisor.analyze(data)
        
        # Check target allocation for conservative risk
        assert result['target_allocation']['stocks'] == 0.3
        assert result['target_allocation']['bonds'] == 0.6
        assert result['target_allocation']['cash'] == 0.1
    
    @pytest.mark.asyncio
    async def test_analyze_aggressive_risk(self, portfolio_advisor):
        data = {
            'holdings': {'stocks': 80000, 'bonds': 15000, 'cash': 5000},
            'risk_tolerance': 'aggressive',
            'investment_amount': 100000
        }
        
        result = await portfolio_advisor.analyze(data)
        
        # Check target allocation for aggressive risk
        assert result['target_allocation']['stocks'] == 0.8
        assert result['target_allocation']['bonds'] == 0.15
        assert result['target_allocation']['cash'] == 0.05
    
    @pytest.mark.asyncio
    async def test_analyze_invalid_data(self, portfolio_advisor):
        invalid_data = {'holdings': {}}  # Missing risk_tolerance
        
        with pytest.raises(ValueError, match="Invalid portfolio data provided"):
            await portfolio_advisor.analyze(invalid_data)