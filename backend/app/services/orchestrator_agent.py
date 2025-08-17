"""
Orchestrator Agent - Master coordinator for all FarmLink-360 agents
"""
from typing import Dict, Any, List, Optional
from langchain.tools import Tool
from langchain.schema import HumanMessage

from app.services.base_agent import BaseAgent
from app.services.irrigation_agent import IrrigationAgent
from app.services.pest_control_agent import PestControlAgent
from app.services.market_agent import MarketAgent
from app.services.credit_agent import CreditAgent

class OrchestratorAgent(BaseAgent):
    """Master agent that orchestrates and coordinates all specialized agents"""
    
    def __init__(self):
        self.specialized_agents = self._initialize_specialized_agents()
        tools = self._create_tools()
        super().__init__("OrchestratorAgent", tools)
    
    def _get_system_prompt(self) -> str:
        return """You are the master orchestrator for FarmLink-360, an AI-powered agricultural advisory system. 
        Your role is to:
        - Understand farmer queries and route them to appropriate specialized agents
        - Coordinate multiple agents when complex queries require multiple perspectives
        - Synthesize information from different agents into comprehensive recommendations
        - Manage the overall conversation flow and context
        - Ensure farmers receive holistic, actionable advice
        
        You have access to specialized agents for:
        - Irrigation and water management
        - Pest control and disease management
        - Market analysis and price optimization
        - Credit analysis and loan assistance
        
        Always consider the interconnected nature of farming decisions and provide integrated solutions."""
    
    def _get_agent_description(self) -> str:
        return "Master orchestrator that coordinates all specialized agricultural agents for comprehensive farm management"
    
    def _initialize_specialized_agents(self) -> Dict[str, BaseAgent]:
        """Initialize all specialized agents"""
        return {
            "irrigation": IrrigationAgent(),
            "pest_control": PestControlAgent(),
            "market": MarketAgent(),
            "credit": CreditAgent()
        }
    
    def _create_tools(self) -> List[Tool]:
        """Create tools for the orchestrator agent"""
        return [
            Tool(
                name="route_query",
                description="Route a query to the most appropriate specialized agent",
                func=self._route_query
            ),
            Tool(
                name="multi_agent_consultation",
                description="Consult multiple agents for complex queries requiring multiple perspectives",
                func=self._multi_agent_consultation
            ),
            Tool(
                name="synthesize_recommendations",
                description="Synthesize recommendations from multiple agents into comprehensive advice",
                func=self._synthesize_recommendations
            ),
            Tool(
                name="get_agent_status",
                description="Get status and information about all available agents",
                func=self._get_agent_status
            ),
            Tool(
                name="create_farm_plan",
                description="Create a comprehensive farm management plan using multiple agents",
                func=self._create_farm_plan
            )
        ]
    
    def _route_query(self, query: str, query_type: str = None) -> str:
        """Route a query to the most appropriate specialized agent"""
        # Auto-detect query type if not provided
        if not query_type:
            query_type = self._detect_query_type(query)
        
        # Route to appropriate agent
        if query_type in self.specialized_agents:
            agent = self.specialized_agents[query_type]
            result = agent.process_query(query)
            
            if result["success"]:
                return f"""Query routed to {agent.agent_name}:
                
                {result['response']}
                
                Agent: {agent.agent_name}
                Timestamp: {result['timestamp']}"""
            else:
                return f"Error processing query with {agent.agent_name}: {result['error']}"
        else:
            return f"Unable to route query. Available agents: {', '.join(self.specialized_agents.keys())}"
    
    def _detect_query_type(self, query: str) -> str:
        """Automatically detect the type of query"""
        query_lower = query.lower()
        
        # Irrigation-related keywords
        if any(word in query_lower for word in ["water", "irrigation", "moisture", "drought", "flooding"]):
            return "irrigation"
        
        # Pest control-related keywords
        if any(word in query_lower for word in ["pest", "disease", "fungus", "insect", "treatment", "control"]):
            return "pest_control"
        
        # Market-related keywords
        if any(word in query_lower for word in ["price", "market", "sell", "buy", "cost", "profit", "revenue"]):
            return "market"
        
        # Credit-related keywords
        if any(word in query_lower for word in ["loan", "credit", "finance", "money", "cost", "investment"]):
            return "credit"
        
        # Default to general consultation
        return "general"
    
    def _multi_agent_consultation(self, query: str, required_agents: List[str] = None) -> str:
        """Consult multiple agents for complex queries"""
        if not required_agents:
            required_agents = self._identify_required_agents(query)
        
        consultation_results = {}
        
        for agent_type in required_agents:
            if agent_type in self.specialized_agents:
                agent = self.specialized_agents[agent_type]
                result = agent.process_query(query)
                consultation_results[agent_type] = result
        
        # Synthesize results
        synthesis = self._synthesize_recommendations(consultation_results)
        
        return f"""Multi-Agent Consultation Results:
        
        Query: {query}
        Consulted Agents: {', '.join(required_agents)}
        
        Individual Responses:
        {chr(10).join(f'{agent_type}: {result.get("response", "No response")[:200]}...' for agent_type, result in consultation_results.items())}
        
        Synthesized Recommendation:
        {synthesis}"""
    
    def _identify_required_agents(self, query: str) -> List[str]:
        """Identify which agents should be consulted for a complex query"""
        query_lower = query.lower()
        required_agents = []
        
        # Check for multi-domain queries
        if any(word in query_lower for word in ["farm plan", "comprehensive", "overall", "strategy"]):
            required_agents = ["irrigation", "pest_control", "market", "credit"]
        elif any(word in query_lower for word in ["crop planning", "seasonal", "year-round"]):
            required_agents = ["irrigation", "pest_control", "market"]
        elif any(word in query_lower for word in ["financial planning", "investment", "budget"]):
            required_agents = ["market", "credit"]
        elif any(word in query_lower for word in ["risk management", "sustainability"]):
            required_agents = ["irrigation", "pest_control", "market"]
        
        # If no specific pattern, use general routing
        if not required_agents:
            primary_agent = self._detect_query_type(query)
            required_agents = [primary_agent]
        
        return required_agents
    
    def _synthesize_recommendations(self, agent_results: Dict[str, Dict[str, Any]]) -> str:
        """Synthesize recommendations from multiple agents"""
        if not agent_results:
            return "No agent results to synthesize."
        
        synthesis = "Comprehensive Farm Management Recommendations:\n\n"
        
        # Group recommendations by category
        categories = {
            "irrigation": "Water Management",
            "pest_control": "Pest & Disease Management", 
            "market": "Market & Financial",
            "credit": "Financial Planning"
        }
        
        for agent_type, result in agent_results.items():
            if result.get("success") and result.get("response"):
                category = categories.get(agent_type, agent_type.title())
                synthesis += f"{category}:\n"
                synthesis += f"{result['response']}\n\n"
        
        # Add cross-cutting recommendations
        synthesis += "Cross-Cutting Considerations:\n"
        synthesis += "- Ensure all recommendations align with your overall farm goals\n"
        synthesis += "- Consider seasonal timing and dependencies between different activities\n"
        synthesis += "- Monitor and adjust plans based on weather and market conditions\n"
        synthesis += "- Maintain records to track the effectiveness of implemented strategies\n"
        
        return synthesis
    
    def _get_agent_status(self) -> str:
        """Get status and information about all available agents"""
        status_report = "FarmLink-360 Agent Status Report:\n\n"
        
        for agent_type, agent in self.specialized_agents.items():
            agent_info = agent.get_agent_info()
            status_report += f"{agent_type.title()} Agent:\n"
            status_report += f"- Name: {agent_info['name']}\n"
            status_report += f"- Description: {agent_info['description']}\n"
            status_report += f"- Tools: {', '.join(agent_info['tools'])}\n"
            status_report += f"- Memory: {agent_info['memory_size']} messages\n"
            status_report += f"- Model: {agent_info['llm_model']}\n"
            status_report += f"- Temperature: {agent_info['temperature']}\n\n"
        
        return status_report
    
    def _create_farm_plan(self, farm_size: float, crop_mix: List[str], 
                          location: str, farmer_experience: str, 
                          financial_goals: str) -> str:
        """Create a comprehensive farm management plan using multiple agents"""
        # Create a comprehensive query for the farm plan
        farm_plan_query = f"""Create a comprehensive farm management plan for:
        - Farm size: {farm_size} acres
        - Crops: {', '.join(crop_mix)}
        - Location: {location}
        - Experience level: {farmer_experience}
        - Financial goals: {financial_goals}"""
        
        # Consult all agents for comprehensive planning
        consultation_results = {}
        
        # Irrigation planning
        irrigation_query = f"Create irrigation strategy for {farm_size} acre farm growing {', '.join(crop_mix)} in {location}"
        consultation_results["irrigation"] = self.specialized_agents["irrigation"].process_query(irrigation_query)
        
        # Pest management planning
        pest_query = f"Create pest management strategy for {', '.join(crop_mix)} in {location}"
        consultation_results["pest_control"] = self.specialized_agents["pest_control"].process_query(pest_query)
        
        # Market strategy
        market_query = f"Create market strategy for {', '.join(crop_mix)} considering {financial_goals}"
        consultation_results["market"] = self.specialized_agents["market"].process_query(market_query)
        
        # Financial planning
        credit_query = f"Create financial plan for {farm_size} acre farm with {farmer_experience} experience"
        consultation_results["credit"] = self.specialized_agents["credit"].process_query(credit_query)
        
        # Synthesize the comprehensive plan
        comprehensive_plan = self._synthesize_recommendations(consultation_results)
        
        return f"""Comprehensive Farm Management Plan
        
        Farm Profile:
        - Size: {farm_size} acres
        - Crops: {', '.join(crop_mix)}
        - Location: {location}
        - Experience: {farmer_experience}
        - Goals: {financial_goals}
        
        {comprehensive_plan}
        
        Implementation Timeline:
        - Immediate (Next 30 days): Set up monitoring and planning systems
        - Short-term (1-3 months): Implement irrigation and pest management strategies
        - Medium-term (3-6 months): Execute market strategies and financial planning
        - Long-term (6-12 months): Review and optimize all systems
        
        Success Metrics:
        - Water use efficiency improvements
        - Pest damage reduction
        - Market price optimization
        - Financial performance metrics
        
        Regular Review Schedule:
        - Weekly: Monitor irrigation and pest conditions
        - Monthly: Review market trends and financial performance
        - Quarterly: Comprehensive strategy review and adjustment
        - Annually: Full system evaluation and planning for next season"""
    
    def process_complex_query(self, query: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Process complex queries that may require multiple agents"""
        # Analyze query complexity
        complexity = self._assess_query_complexity(query)
        
        if complexity == "simple":
            # Route to single agent
            return self._route_query(query)
        elif complexity == "moderate":
            # Use multi-agent consultation
            return self._multi_agent_consultation(query)
        else:
            # Create comprehensive plan
            return self._create_farm_plan_from_query(query)
    
    def _assess_query_complexity(self, query: str) -> str:
        """Assess the complexity of a query"""
        query_lower = query.lower()
        
        # Simple queries (single domain)
        simple_indicators = ["water", "pest", "price", "loan", "irrigation", "disease"]
        if any(indicator in query_lower for indicator in simple_indicators):
            return "simple"
        
        # Complex queries (multiple domains)
        complex_indicators = ["farm plan", "comprehensive", "overall strategy", "year-round", "integrated"]
        if any(indicator in query_lower for indicator in complex_indicators):
            return "complex"
        
        # Moderate complexity
        return "moderate"
    
    def _create_farm_plan_from_query(self, query: str) -> str:
        """Create a farm plan from a complex query"""
        # Extract farm details from query (this would be more sophisticated in practice)
        farm_details = self._extract_farm_details(query)
        
        # Create a structured farm plan query
        plan_query = f"""Create a comprehensive farm management plan based on:
        {query}
        
        Farm Details: {farm_details}"""
        
        # Use the existing farm plan creation method
        return self._create_farm_plan(
            farm_size=farm_details.get("size", 100),
            crop_mix=farm_details.get("crops", ["wheat", "corn"]),
            location=farm_details.get("location", "general"),
            farmer_experience=farm_details.get("experience", "moderate"),
            financial_goals=farm_details.get("goals", "profitability and sustainability")
        )
    
    def _extract_farm_details(self, query: str) -> Dict[str, Any]:
        """Extract farm details from a query (simplified version)"""
        # This is a simplified extraction - in practice, you'd use more sophisticated NLP
        details = {}
        
        if "acre" in query.lower():
            details["size"] = 100  # Default size
        if any(crop in query.lower() for crop in ["wheat", "corn", "soybeans", "rice"]):
            details["crops"] = ["wheat", "corn"]  # Default crops
        if any(location in query.lower() for location in ["north", "south", "east", "west"]):
            details["location"] = "general"
        if any(exp in query.lower() for exp in ["beginner", "experienced", "expert"]):
            details["experience"] = "moderate"
        
        return details
