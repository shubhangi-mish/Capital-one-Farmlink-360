"""
Credit and Loan Agent - Handles financial analysis and loan assistance
"""
from typing import Dict, Any, List
from langchain.tools import Tool

from app.services.base_agent import BaseAgent

class CreditAgent(BaseAgent):
    """Agent specialized in credit analysis and loan assistance"""
    
    def __init__(self):
        tools = self._create_tools()
        super().__init__("CreditAgent", tools)
    
    def _get_system_prompt(self) -> str:
        return """You are an expert agricultural credit and loan assistance agent. 
        Your expertise includes:
        - Credit score analysis and improvement strategies
        - Loan application assistance and documentation
        - Financial planning and budgeting for farmers
        - Risk assessment and mitigation strategies
        - Government loan programs and subsidies
        - Investment planning and ROI analysis
        
        Always prioritize financial sustainability and risk management.
        Provide clear, actionable advice with realistic expectations.
        Consider both short-term needs and long-term financial health."""
    
    def _get_agent_description(self) -> str:
        return "Expert agent for credit analysis, loan assistance, and agricultural financial planning"
    
    def _create_tools(self) -> List[Tool]:
        """Create tools for the credit agent"""
        return [
            Tool(
                name="assess_credit_eligibility",
                description="Assess credit eligibility for agricultural loans based on financial profile",
                func=self._assess_credit_eligibility
            ),
            Tool(
                name="calculate_loan_affordability",
                description="Calculate loan affordability and recommend loan amounts",
                func=self._calculate_loan_affordability
            ),
            Tool(
                name="recommend_loan_products",
                description="Recommend appropriate loan products based on farmer's needs and profile",
                func=self._recommend_loan_products
            ),
            Tool(
                name="create_financial_plan",
                description="Create a comprehensive financial plan for agricultural operations",
                func=self._create_financial_plan
            ),
            Tool(
                name="analyze_investment_opportunities",
                description="Analyze investment opportunities and calculate potential returns",
                func=self._analyze_investment_opportunities
            )
        ]
    
    def _assess_credit_eligibility(self, credit_score: int, annual_income: float, 
                                  debt_to_income: float, farming_experience: int, 
                                  collateral_value: float) -> str:
        """Assess credit eligibility for agricultural loans"""
        # Credit score categories
        if credit_score >= 750:
            credit_category = "excellent"
            approval_probability = "very high"
        elif credit_score >= 700:
            credit_category = "good"
            approval_probability = "high"
        elif credit_score >= 650:
            credit_category = "fair"
            approval_probability = "moderate"
        elif credit_score >= 600:
            credit_category = "poor"
            approval_probability = "low"
        else:
            credit_category = "very poor"
            approval_probability = "very low"
        
        # Debt-to-income analysis
        dti_status = "good"
        if debt_to_income > 0.43:
            dti_status = "poor"
        elif debt_to_income > 0.36:
            dti_status = "fair"
        
        # Overall assessment
        if credit_score >= 700 and debt_to_income <= 0.36 and farming_experience >= 3:
            overall_eligibility = "highly eligible"
        elif credit_score >= 650 and debt_to_income <= 0.43 and farming_experience >= 1:
            overall_eligibility = "eligible with conditions"
        else:
            overall_eligibility = "may need improvement"
        
        recommendations = []
        if credit_score < 700:
            recommendations.append("Work on improving credit score through timely payments")
        if debt_to_income > 0.36:
            recommendations.append("Reduce existing debt to improve debt-to-income ratio")
        if farming_experience < 3:
            recommendations.append("Consider starting with smaller loans to build credit history")
        
        return f"""Credit Eligibility Assessment:
        - Credit score: {credit_score} ({credit_category})
        - Annual income: ${annual_income:,.2f}
        - Debt-to-income ratio: {debt_to_income:.1%} ({dti_status})
        - Farming experience: {farming_experience} years
        - Collateral value: ${collateral_value:,.2f}
        
        Assessment Results:
        - Credit category: {credit_category}
        - Approval probability: {approval_probability}
        - Overall eligibility: {overall_eligibility}
        
        Strengths:
        - {'Strong credit history' if credit_score >= 700 else 'Credit score needs improvement'}
        - {'Good debt management' if debt_to_income <= 0.36 else 'Debt management needs attention'}
        - {'Experienced farmer' if farming_experience >= 3 else 'New farmer - may need guidance'}
        
        Recommendations:
        {chr(10).join(f'- {rec}' for rec in recommendations)}
        
        Next Steps:
        - Review credit report for any errors
        - Prepare loan application documentation
        - Consider government loan programs if eligible"""
    
    def _calculate_loan_affordability(self, annual_income: float, monthly_expenses: float, 
                                    existing_debt_payments: float, loan_term: int, 
                                    interest_rate: float) -> str:
        """Calculate loan affordability and recommend loan amounts"""
        # Calculate available monthly income
        monthly_income = annual_income / 12
        available_income = monthly_income - monthly_expenses - existing_debt_payments
        
        # Calculate maximum loan amount using 28% rule (housing/loan expenses)
        max_monthly_payment = monthly_income * 0.28
        available_for_loan = min(available_income, max_monthly_payment)
        
        # Calculate loan amount using amortization formula
        if interest_rate > 0 and loan_term > 0:
            monthly_rate = interest_rate / 12 / 100
            loan_amount = available_for_loan * ((1 - (1 + monthly_rate) ** (-loan_term * 12)) / monthly_rate)
        else:
            loan_amount = available_for_loan * loan_term * 12
        
        # Conservative recommendation (80% of max)
        conservative_loan = loan_amount * 0.8
        
        # Risk assessment
        risk_level = "low"
        if available_income < monthly_expenses * 0.5:
            risk_level = "high"
        elif available_income < monthly_expenses * 0.8:
            risk_level = "moderate"
        
        return f"""Loan Affordability Analysis:
        - Annual income: ${annual_income:,.2f}
        - Monthly expenses: ${monthly_expenses:,.2f}
        - Existing debt payments: ${existing_debt_payments:,.2f}
        - Loan term: {loan_term} years
        - Interest rate: {interest_rate:.2f}%
        
        Financial Capacity:
        - Monthly income: ${monthly_income:,.2f}
        - Available income: ${available_income:,.2f}
        - Maximum monthly payment: ${max_monthly_payment:,.2f}
        
        Loan Recommendations:
        - Maximum loan amount: ${loan_amount:,.2f}
        - Conservative recommendation: ${conservative_loan:,.2f}
        - Risk level: {risk_level}
        
        Monthly Payment Breakdown:
        - Principal and interest: ${available_for_loan:,.2f}
        - Total monthly obligations: ${available_for_loan + existing_debt_payments:,.2f}
        - Debt-to-income ratio: {((available_for_loan + existing_debt_payments) / monthly_income):.1%}
        
        Risk Considerations:
        - {'Low risk: Strong financial position' if risk_level == 'low' else 'Moderate risk: Monitor expenses' if risk_level == 'moderate' else 'High risk: Consider reducing expenses first'}
        - Emergency fund should cover 3-6 months of expenses
        - Consider crop insurance for income protection"""
    
    def _recommend_loan_products(self, loan_purpose: str, loan_amount: float, 
                                credit_profile: str, farming_type: str) -> str:
        """Recommend appropriate loan products"""
        loan_products = {
            "operating_loan": {
                "description": "Short-term loans for day-to-day farming operations",
                "amount_range": "$5,000 - $500,000",
                "term": "3 months - 1 year",
                "use_cases": ["seed and fertilizer", "fuel and equipment", "labor costs"],
                "requirements": ["crop plan", "financial statements", "collateral"]
            },
            "equipment_loan": {
                "description": "Medium-term loans for farm equipment and machinery",
                "amount_range": "$10,000 - $1,000,000",
                "term": "3-7 years",
                "use_cases": ["tractors", "harvesters", "irrigation systems"],
                "requirements": ["equipment specifications", "dealer quotes", "down payment"]
            },
            "real_estate_loan": {
                "description": "Long-term loans for land purchase and farm buildings",
                "amount_range": "$50,000 - $5,000,000",
                "term": "15-30 years",
                "use_cases": ["land purchase", "barn construction", "storage facilities"],
                "requirements": ["appraisal", "title search", "significant down payment"]
            },
            "microloan": {
                "description": "Small loans for beginning farmers and small operations",
                "amount_range": "$500 - $50,000",
                "term": "1-7 years",
                "use_cases": ["small equipment", "livestock", "marketing"],
                "requirements": ["business plan", "credit check", "minimal collateral"]
            }
        }
        
        # Select appropriate products based on criteria
        recommended_products = []
        if loan_amount <= 50000:
            recommended_products.append("microloan")
        if loan_purpose in ["operations", "seed", "fertilizer"]:
            recommended_products.append("operating_loan")
        if loan_purpose in ["equipment", "machinery"]:
            recommended_products.append("equipment_loan")
        if loan_purpose in ["land", "buildings"]:
            recommended_products.append("real_estate_loan")
        
        # Remove duplicates
        recommended_products = list(set(recommended_products))
        
        recommendation = f"""Loan Product Recommendations for {loan_purpose}:
        - Loan amount: ${loan_amount:,.2f}
        - Credit profile: {credit_profile}
        - Farming type: {farming_type}
        
        Recommended Products:"""
        
        for product in recommended_products:
            info = loan_products[product]
            recommendation += f"""
        
        {product.replace('_', ' ').title()}:
        - Description: {info['description']}
        - Amount range: {info['amount_range']}
        - Term: {info['term']}
        - Use cases: {', '.join(info['use_cases'])}
        - Requirements: {', '.join(info['requirements'])}"""
        
        recommendation += """
        
        Application Process:
        1. Gather required documentation
        2. Complete loan application
        3. Submit to lender
        4. Underwriting review
        5. Loan approval and closing
        
        Tips for Success:
        - Prepare detailed business plan
        - Organize financial records
        - Research multiple lenders
        - Consider government programs
        - Build strong credit history"""
        
        return recommendation
    
    def _create_financial_plan(self, farm_size: float, crop_mix: List[str], 
                              expected_yields: Dict[str, float], market_prices: Dict[str, float],
                              operating_costs: float, debt_obligations: float) -> str:
        """Create a comprehensive financial plan"""
        # Calculate projected revenue
        projected_revenue = sum(expected_yields.get(crop, 0) * market_prices.get(crop, 0) for crop in crop_mix)
        
        # Calculate net income
        net_income = projected_revenue - operating_costs - debt_obligations
        
        # Calculate profit margin
        profit_margin = (net_income / projected_revenue * 100) if projected_revenue > 0 else 0
        
        # Financial health indicators
        debt_service_ratio = debt_obligations / projected_revenue if projected_revenue > 0 else 0
        operating_margin = (projected_revenue - operating_costs) / projected_revenue if projected_revenue > 0 else 0
        
        # Recommendations based on financial ratios
        recommendations = []
        if debt_service_ratio > 0.4:
            recommendations.append("High debt burden - consider debt restructuring")
        if operating_margin < 0.2:
            recommendations.append("Low operating margin - review cost structure")
        if profit_margin < 0.1:
            recommendations.append("Low profitability - consider crop diversification")
        
        return f"""Financial Plan for {farm_size:.1f} acre farm:
        - Crop mix: {', '.join(crop_mix)}
        
        Revenue Projections:
        - Expected yields: {', '.join(f'{crop}: {yield_val:.1f} tons' for crop, yield_val in expected_yields.items())}
        - Market prices: {', '.join(f'{crop}: ${price:.2f}/ton' for crop, price in market_prices.items())}
        - Projected revenue: ${projected_revenue:,.2f}
        
        Cost Structure:
        - Operating costs: ${operating_costs:,.2f}
        - Debt obligations: ${debt_obligations:,.2f}
        - Total costs: ${operating_costs + debt_obligations:,.2f}
        
        Financial Performance:
        - Net income: ${net_income:,.2f}
        - Profit margin: {profit_margin:.1f}%
        - Operating margin: {operating_margin:.1%}
        - Debt service ratio: {debt_service_ratio:.1%}
        
        Financial Health Assessment:
        - {'Strong financial position' if profit_margin > 0.15 else 'Moderate financial position' if profit_margin > 0.05 else 'Financial improvement needed'}
        - {'Manageable debt levels' if debt_service_ratio < 0.3 else 'High debt levels - monitor closely'}
        
        Recommendations:
        {chr(10).join(f'- {rec}' for rec in recommendations)}
        
        Risk Management:
        - Maintain emergency fund (3-6 months of expenses)
        - Consider crop insurance for yield protection
        - Diversify crop portfolio to reduce market risk
        - Monitor market conditions and adjust plans accordingly"""
    
    def _analyze_investment_opportunities(self, investment_type: str, initial_cost: float, 
                                        expected_return: float, time_horizon: int, 
                                        risk_level: str) -> str:
        """Analyze investment opportunities and calculate potential returns"""
        # Calculate return metrics
        total_return = expected_return - initial_cost
        roi = (total_return / initial_cost * 100) if initial_cost > 0 else 0
        annual_roi = roi / time_horizon if time_horizon > 0 else 0
        
        # Risk-adjusted return
        risk_multipliers = {"low": 1.0, "moderate": 0.8, "high": 0.6}
        risk_adjusted_roi = annual_roi * risk_multipliers.get(risk_level.lower(), 0.8)
        
        # Investment recommendation
        if risk_adjusted_roi > 15:
            recommendation = "Excellent investment opportunity"
        elif risk_adjusted_roi > 10:
            recommendation = "Good investment opportunity"
        elif risk_adjusted_roi > 5:
            recommendation = "Moderate investment opportunity"
        else:
            recommendation = "Consider alternative investments"
        
        # Risk factors
        risk_factors = []
        if risk_level.lower() == "high":
            risk_factors.extend(["Market volatility", "Regulatory changes", "Technology obsolescence"])
        elif risk_level.lower() == "moderate":
            risk_factors.extend(["Market fluctuations", "Operational risks", "Competition"])
        else:
            risk_factors.extend(["Minimal market risk", "Stable returns", "Predictable outcomes"])
        
        return f"""Investment Analysis for {investment_type}:
        - Initial cost: ${initial_cost:,.2f}
        - Expected return: ${expected_return:,.2f}
        - Time horizon: {time_horizon} years
        - Risk level: {risk_level}
        
        Return Metrics:
        - Total return: ${total_return:,.2f}
        - ROI: {roi:.1f}%
        - Annual ROI: {annual_roi:.1f}%
        - Risk-adjusted ROI: {risk_adjusted_roi:.1f}%
        
        Investment Assessment:
        - Recommendation: {recommendation}
        - Risk-adjusted return: {'Above average' if risk_adjusted_roi > 10 else 'Average' if risk_adjusted_roi > 5 else 'Below average'}
        
        Risk Factors:
        {chr(10).join(f'- {factor}' for factor in risk_factors)}
        
        Considerations:
        - Ensure investment aligns with farm operations
        - Consider cash flow impact of initial investment
        - Evaluate alternative investment opportunities
        - Monitor investment performance regularly
        
        Next Steps:
        - Conduct detailed feasibility study
        - Review financing options
        - Develop implementation timeline
        - Establish performance metrics"""
    
    def process_credit_query(self, query: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Process credit-specific queries with enhanced context"""
        # Add credit-specific context
        if context:
            context["agent_type"] = "credit_assistance"
            context["specialization"] = "financial_planning"
        
        return self.process_query(query, context)
