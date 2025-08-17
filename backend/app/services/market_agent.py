"""
Market Optimization Agent - Handles market analysis and price optimization
"""
from typing import Dict, Any, List
from langchain.tools import Tool

from app.services.base_agent import BaseAgent

class MarketAgent(BaseAgent):
    """Agent specialized in market analysis and price optimization"""
    
    def __init__(self):
        tools = self._create_tools()
        super().__init__("MarketAgent", tools)
    
    def _get_system_prompt(self) -> str:
        return """You are an expert agricultural market analysis and price optimization agent. 
        Your expertise includes:
        - Market price analysis and trends
        - Supply and demand forecasting
        - Optimal selling timing recommendations
        - Market risk assessment
        - Transportation and logistics optimization
        - Contract negotiation strategies
        
        Always consider local market conditions, seasonal variations, and global market trends.
        Provide data-driven recommendations with clear risk assessments.
        Consider both immediate and long-term market strategies."""
    
    def _get_agent_description(self) -> str:
        return "Expert agent for market analysis, price optimization, and agricultural trade strategies"
    
    def _create_tools(self) -> List[Tool]:
        """Create tools for the market agent"""
        return [
            Tool(
                name="analyze_market_trends",
                description="Analyze market trends for specific crops and provide price forecasts",
                func=self._analyze_market_trends
            ),
            Tool(
                name="optimize_selling_timing",
                description="Recommend optimal selling timing based on market conditions and crop maturity",
                func=self._optimize_selling_timing
            ),
            Tool(
                name="assess_market_risk",
                description="Assess market risks and provide mitigation strategies",
                func=self._assess_market_risk
            ),
            Tool(
                name="calculate_transport_costs",
                description="Calculate transportation costs and optimize logistics",
                func=self._calculate_transport_costs
            ),
            Tool(
                name="recommend_market_strategies",
                description="Recommend comprehensive market strategies for different crops",
                func=self._recommend_market_strategies
            )
        ]
    
    def _analyze_market_trends(self, crop_type: str, market_location: str, 
                               time_period: str, historical_data: str) -> str:
        """Analyze market trends and provide price forecasts"""
        # This would integrate with actual market data APIs
        # For now, providing intelligent analysis based on common patterns
        
        trend_analysis = f"""Market Trend Analysis for {crop_type} in {market_location}:
        - Analysis period: {time_period}
        - Historical context: {historical_data}
        
        Current Market Indicators:"""
        
        # Simulate trend analysis based on crop type
        if "wheat" in crop_type.lower():
            trend_analysis += """
        - Global wheat prices showing upward trend due to supply constraints
        - Local demand remains stable with seasonal variations
        - Export opportunities increasing in regional markets
        - Price volatility expected due to weather uncertainties"""
        elif "rice" in crop_type.lower():
            trend_analysis += """
        - Rice prices stable with moderate growth expectations
        - Domestic consumption driving local market
        - Export potential limited by international competition
        - Seasonal price fluctuations typical"""
        else:
            trend_analysis += """
        - General agricultural commodity trends showing mixed signals
        - Local market conditions vary by crop type
        - Weather and supply chain factors influencing prices
        - Monitor local market reports for specific insights"""
        
        trend_analysis += """
        
        Price Forecast:
        - Short-term (1-3 months): Moderate increase expected
        - Medium-term (3-6 months): Stable with upward bias
        - Long-term (6-12 months): Dependent on global supply conditions
        
        Recommendations:
        - Monitor weekly price reports
        - Consider forward contracts for price stability
        - Diversify market outlets to reduce risk"""
        
        return trend_analysis
    
    def _optimize_selling_timing(self, crop_type: str, harvest_date: str, 
                                storage_capacity: str, market_conditions: str) -> str:
        """Recommend optimal selling timing"""
        timing_strategies = {
            "immediate_sale": {
                "conditions": ["high current prices", "limited storage", "cash flow needs"],
                "benefits": ["immediate cash flow", "no storage costs", "price certainty"],
                "risks": ["missed price increases", "market timing risk"]
            },
            "gradual_sale": {
                "conditions": ["stable prices", "adequate storage", "flexible cash flow"],
                "benefits": ["price averaging", "reduced market risk", "storage flexibility"],
                "risks": ["storage costs", "price decline risk"]
            },
            "delayed_sale": {
                "conditions": ["expected price increases", "excellent storage", "strong cash position"],
                "benefits": ["potential higher prices", "market timing advantage"],
                "risks": ["storage costs", "price decline risk", "cash flow constraints"]
            }
        }
        
        recommendation = f"""Selling Timing Optimization for {crop_type}:
        - Harvest date: {harvest_date}
        - Storage capacity: {storage_capacity}
        - Market conditions: {market_conditions}
        
        Recommended Strategy: Gradual Sale
        
        Rationale:
        - Balances price optimization with risk management
        - Allows for market timing flexibility
        - Reduces exposure to single price point
        
        Implementation Plan:
        - Week 1-2: Sell 30% of harvest at current prices
        - Week 3-6: Monitor prices and sell 40% based on trends
        - Week 7+: Hold remaining 30% for potential price increases
        
        Risk Mitigation:
        - Set minimum price thresholds
        - Monitor storage costs vs. potential gains
        - Maintain cash flow requirements"""
        
        return recommendation
    
    def _assess_market_risk(self, crop_type: str, market_exposure: float, 
                           price_volatility: float, supply_chain_risk: str) -> str:
        """Assess market risks and provide mitigation strategies"""
        risk_level = "low"
        if market_exposure > 0.7:
            risk_level = "high"
        elif market_exposure > 0.4:
            risk_level = "moderate"
        
        volatility_impact = "minimal"
        if price_volatility > 0.3:
            volatility_impact = "significant"
        elif price_volatility > 0.15:
            volatility_impact = "moderate"
        
        risk_mitigation = [
            "Diversify crop portfolio to reduce single-crop exposure",
            "Use forward contracts to lock in prices",
            "Implement storage strategies for price averaging",
            "Monitor market indicators and adjust strategies accordingly",
            "Maintain relationships with multiple buyers"
        ]
        
        return f"""Market Risk Assessment for {crop_type}:
        - Market exposure: {market_exposure:.1%} ({risk_level} risk)
        - Price volatility: {price_volatility:.1%} ({volatility_impact} impact)
        - Supply chain risk: {supply_chain_risk}
        
        Risk Factors:
        - Price fluctuations affecting revenue predictability
        - Supply chain disruptions impacting delivery
        - Market concentration increasing exposure
        - Seasonal variations creating timing risks
        
        Mitigation Strategies:
        {chr(10).join(f'- {strategy}' for strategy in risk_mitigation)}
        
        Monitoring Requirements:
        - Weekly price monitoring and trend analysis
        - Monthly supply chain risk assessment
        - Quarterly market strategy review
        - Annual portfolio risk evaluation"""
    
    def _calculate_transport_costs(self, distance: float, crop_volume: float, 
                                  transport_mode: str, fuel_prices: float) -> str:
        """Calculate transportation costs and optimize logistics"""
        # Base transport rates (per ton-km)
        base_rates = {
            "truck": 0.15,
            "rail": 0.08,
            "barge": 0.05,
            "air": 1.20
        }
        
        base_rate = base_rates.get(transport_mode.lower(), 0.15)
        
        # Calculate costs
        base_cost = distance * crop_volume * base_rate
        fuel_surcharge = base_cost * (fuel_prices / 100) * 0.3  # 30% of base cost affected by fuel
        total_cost = base_cost + fuel_surcharge
        
        # Cost per ton
        cost_per_ton = total_cost / crop_volume if crop_volume > 0 else 0
        
        optimization_suggestions = []
        if transport_mode.lower() == "truck" and distance > 500:
            optimization_suggestions.append("Consider rail transport for distances >500km")
        if transport_mode.lower() == "rail" and distance < 200:
            optimization_suggestions.append("Truck transport may be more cost-effective for short distances")
        
        return f"""Transportation Cost Analysis:
        - Distance: {distance:.1f} km
        - Volume: {crop_volume:.1f} tons
        - Mode: {transport_mode}
        - Fuel price: ${fuel_prices:.2f}/gallon
        
        Cost Breakdown:
        - Base transport cost: ${base_cost:.2f}
        - Fuel surcharge: ${fuel_surcharge:.2f}
        - Total cost: ${total_cost:.2f}
        - Cost per ton: ${cost_per_ton:.2f}
        
        Optimization Suggestions:
        {chr(10).join(f'- {suggestion}' for suggestion in optimization_suggestions)}
        
        Alternative Modes:
        - Truck: ${distance * crop_volume * 0.15:.2f} (base)
        - Rail: ${distance * crop_volume * 0.08:.2f} (if available)
        - Barge: ${distance * crop_volume * 0.05:.2f} (water routes only)"""
    
    def _recommend_market_strategies(self, crop_portfolio: List[str], 
                                   market_conditions: str, risk_tolerance: str) -> str:
        """Recommend comprehensive market strategies"""
        strategy_framework = {
            "conservative": {
                "approach": "Focus on price stability and risk reduction",
                "tools": ["forward contracts", "diversification", "storage strategies"],
                "timing": "Gradual sales with price averaging"
            },
            "moderate": {
                "approach": "Balance risk and return with market timing",
                "tools": ["mix of contracts and spot sales", "selective storage", "market monitoring"],
                "timing": "Flexible timing based on market conditions"
            },
            "aggressive": {
                "approach": "Maximize returns through market timing",
                "tools": ["spot market sales", "extended storage", "derivatives"],
                "timing": "Hold for optimal prices with higher risk"
            }
        }
        
        strategy = strategy_framework.get(risk_tolerance.lower(), strategy_framework["moderate"])
        
        return f"""Market Strategy Recommendations for {', '.join(crop_portfolio)}:
        - Market conditions: {market_conditions}
        - Risk tolerance: {risk_tolerance}
        
        Recommended Approach: {strategy['approach']}
        
        Strategy Components:
        - Primary tools: {', '.join(strategy['tools'])}
        - Timing strategy: {strategy['timing']}
        
        Implementation Steps:
        1. Market Analysis: Assess current conditions and trends
        2. Portfolio Review: Evaluate crop mix and market exposure
        3. Strategy Development: Create crop-specific marketing plans
        4. Execution: Implement strategies with regular monitoring
        5. Review: Monthly assessment and quarterly strategy updates
        
        Risk Management:
        - Set price thresholds for each crop
        - Monitor market indicators and adjust strategies
        - Maintain cash flow requirements
        - Diversify market outlets and timing
        
        Success Metrics:
        - Price realization vs. market averages
        - Risk-adjusted returns
        - Market timing accuracy
        - Overall portfolio performance"""
    
    def process_market_query(self, query: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Process market-specific queries with enhanced context"""
        # Add market-specific context
        if context:
            context["agent_type"] = "market_optimization"
            context["specialization"] = "price_analysis"
        
        return self.process_query(query, context)
