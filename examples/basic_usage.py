#!/usr/bin/env python3
"""
Basic usage examples for Financial Agents
"""

import asyncio
import sys
import os

# Add the parent directory to the path to import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.portfolio_advisor import PortfolioAdvisor
from agents.risk_analyzer import RiskAnalyzer
from agents.base_agent import AgentConfig
from tools.data_fetcher import FinancialDataFetcher
from tools.portfolio_calculator import PortfolioCalculator

async def portfolio_analysis_example():
    """Example of using the Portfolio Advisor"""
    print("=== Portfolio Analysis Example ===")
    
    # Configure the agent
    config = AgentConfig(
        name="Portfolio Advisor",
        description="Investment portfolio optimization agent"
    )
    
    advisor = PortfolioAdvisor(config)
    
    # Sample portfolio data
    portfolio_data = {
        'holdings': {
            'stocks': 50000,  # $50k in stocks
            'bonds': 30000,   # $30k in bonds
            'cash': 20000     # $20k in cash
        },
        'risk_tolerance': 'moderate',
        'investment_amount': 100000
    }
    
    # Analyze the portfolio
    analysis = await advisor.analyze(portfolio_data)
    
    print(f"Current Allocation: {analysis['current_allocation']}")
    print(f"Target Allocation: {analysis['target_allocation']}")
    print(f"Risk Score: {analysis['risk_score']:.2f}")
    print(f"Rebalancing Needed: {analysis['rebalancing_needed']}")
    print("Recommendations:")
    for rec in analysis['recommendations']:
        print(f"  - {rec}")
    print()

async def risk_analysis_example():
    """Example of using the Risk Analyzer"""
    print("=== Risk Analysis Example ===")
    
    # Configure the agent
    config = AgentConfig(
        name="Risk Analyzer",
        description="Portfolio risk assessment agent"
    )
    
    analyzer = RiskAnalyzer(config)
    
    # Sample return data (daily returns)
    import numpy as np
    np.random.seed(42)  # For reproducible results
    returns = np.random.normal(0.001, 0.02, 252)  # 1 year of daily returns
    benchmark_returns = np.random.normal(0.0008, 0.015, 252)  # Market returns
    
    risk_data = {
        'returns': returns.tolist(),
        'benchmark_returns': benchmark_returns.tolist()
    }
    
    # Analyze risk
    analysis = await analyzer.analyze(risk_data)
    
    print(f"Risk Level: {analysis['risk_level']}")
    print("Risk Metrics:")
    for metric, value in analysis['risk_metrics'].items():
        print(f"  {metric}: {value:.4f}")
    
    print("Recommendations:")
    for rec in analysis['recommendations']:
        print(f"  - {rec}")
    
    print("Stress Test Scenarios:")
    for scenario, impact in analysis['stress_test_scenarios'].items():
        print(f"  {scenario}: {impact:.4f}")
    print()

def data_fetcher_example():
    """Example of using the Data Fetcher"""
    print("=== Data Fetcher Example ===")
    
    fetcher = FinancialDataFetcher()
    
    # Fetch stock data
    symbols = ['AAPL', 'GOOGL', 'MSFT']
    data = fetcher.get_stock_data(symbols, period='1m')  # 1 month of data
    
    for symbol, df in data.items():
        if not df.empty:
            print(f"{symbol}: {len(df)} days of data")
            print(f"  Latest Close: ${df['Close'].iloc[-1]:.2f}")
            
            # Calculate returns
            returns = fetcher.calculate_returns(df)
            print(f"  Average Daily Return: {returns.mean():.4f}")
            print(f"  Volatility: {returns.std():.4f}")
        else:
            print(f"{symbol}: No data available")
    
    # Get market indices
    indices = fetcher.get_market_indices('1m')
    print(f"\nMarket Indices: {list(indices.keys())}")
    print()

def portfolio_calculator_example():
    """Example of using the Portfolio Calculator"""
    print("=== Portfolio Calculator Example ===")
    
    calculator = PortfolioCalculator()
    
    # Generate sample returns
    import numpy as np
    np.random.seed(42)
    returns = np.random.normal(0.001, 0.02, 252)
    
    # Calculate portfolio metrics
    metrics = calculator.calculate_portfolio_metrics(returns)
    
    print("Portfolio Metrics:")
    for metric, value in metrics.items():
        if 'return' in metric or 'ratio' in metric:
            print(f"  {metric}: {value:.4f}")
        else:
            print(f"  {metric}: {value:.4f}")
    
    # Example rebalancing calculation
    current_weights = {'AAPL': 0.4, 'GOOGL': 0.3, 'MSFT': 0.3}
    target_weights = {'AAPL': 0.33, 'GOOGL': 0.33, 'MSFT': 0.34}
    portfolio_value = 100000
    
    trades = calculator.rebalance_portfolio(current_weights, target_weights, portfolio_value)
    
    print("\nRebalancing Trades:")
    for asset, trade_info in trades.items():
        print(f"  {asset}: {trade_info['trade_type']} ${abs(trade_info['trade_value']):.2f}")
    print()

async def main():
    """Run all examples"""
    print("Financial Agents - Basic Usage Examples\n")
    
    await portfolio_analysis_example()
    await risk_analysis_example()
    data_fetcher_example()
    portfolio_calculator_example()
    
    print("All examples completed!")

if __name__ == "__main__":
    asyncio.run(main())