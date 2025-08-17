"""
Agent Service - Unified interface for all FarmLink-360 agents
"""
from typing import Dict, Any, List, Optional
from fastapi import HTTPException
import logging

from app.services.orchestrator_agent import OrchestratorAgent
from app.services.irrigation_agent import IrrigationAgent
from app.services.pest_control_agent import PestControlAgent
from app.services.market_agent import MarketAgent
from app.services.credit_agent import CreditAgent
from app.core.agent_config import AgentConfig

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AgentService:
    """Service class that provides unified access to all agents"""
    
    def __init__(self):
        self.orchestrator = None
        self.agents = {}
        self._initialize_agents()
    
    def _initialize_agents(self):
        """Initialize all agents"""
        try:
            # Validate configuration first
            config_status = AgentConfig.validate_config()
            if not config_status["valid"]:
                logger.warning(f"Agent configuration issues: {config_status['issues']}")
            
            # Initialize orchestrator (which initializes all specialized agents)
            self.orchestrator = OrchestratorAgent()
            
            # Initialize individual agents for direct access
            self.agents = {
                "orchestrator": self.orchestrator,
                "irrigation": IrrigationAgent(),
                "pest_control": PestControlAgent(),
                "market": MarketAgent(),
                "credit": CreditAgent()
            }
            
            logger.info("All agents initialized successfully")
            
        except Exception as e:
            logger.error(f"Error initializing agents: {str(e)}")
            raise HTTPException(status_code=500, detail=f"Failed to initialize agents: {str(e)}")
    
    def process_query(self, query: str, agent_type: str = "auto", 
                     context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Process a query using the specified agent or auto-detect"""
        try:
            if agent_type == "auto" or agent_type == "orchestrator":
                # Use orchestrator for intelligent routing
                if self._is_complex_query(query):
                    result = self.orchestrator.process_complex_query(query, context)
                else:
                    result = self.orchestrator.process_query(query, context)
            elif agent_type in self.agents:
                # Use specific agent
                agent = self.agents[agent_type]
                result = agent.process_query(query, context)
            else:
                raise HTTPException(status_code=400, detail=f"Unknown agent type: {agent_type}")
            
            # Add metadata
            result["agent_service"] = "FarmLink-360"
            result["query_processed"] = query
            result["agent_used"] = agent_type
            
            return result
            
        except Exception as e:
            logger.error(f"Error processing query: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "query": query,
                "agent_type": agent_type,
                "agent_service": "FarmLink-360"
            }
    
    def _is_complex_query(self, query: str) -> bool:
        """Determine if a query is complex and needs orchestrator"""
        complex_indicators = [
            "farm plan", "comprehensive", "overall strategy", "year-round", 
            "integrated", "multiple", "all", "everything", "complete"
        ]
        
        query_lower = query.lower()
        return any(indicator in query_lower for indicator in complex_indicators)
    
    def get_agent_info(self, agent_type: str = None) -> Dict[str, Any]:
        """Get information about agents"""
        try:
            if agent_type:
                if agent_type in self.agents:
                    return self.agents[agent_type].get_agent_info()
                else:
                    raise HTTPException(status_code=400, detail=f"Unknown agent type: {agent_type}")
            else:
                # Return info for all agents
                all_info = {}
                for name, agent in self.agents.items():
                    all_info[name] = agent.get_agent_info()
                return all_info
                
        except Exception as e:
            logger.error(f"Error getting agent info: {str(e)}")
            return {"error": str(e)}
    
    def get_agent_status(self) -> str:
        """Get comprehensive status of all agents"""
        try:
            return self.orchestrator._get_agent_status()
        except Exception as e:
            logger.error(f"Error getting agent status: {str(e)}")
            return f"Error retrieving agent status: {str(e)}"
    
    def clear_agent_memory(self, agent_type: str = None):
        """Clear memory for specified agent or all agents"""
        try:
            if agent_type:
                if agent_type in self.agents:
                    self.agents[agent_type].clear_memory()
                    logger.info(f"Cleared memory for {agent_type} agent")
                else:
                    raise HTTPException(status_code=400, detail=f"Unknown agent type: {agent_type}")
            else:
                # Clear memory for all agents
                for name, agent in self.agents.items():
                    agent.clear_memory()
                logger.info("Cleared memory for all agents")
                
        except Exception as e:
            logger.error(f"Error clearing agent memory: {str(e)}")
            raise HTTPException(status_code=500, detail=f"Failed to clear agent memory: {str(e)}")
    
    def get_agent_memory_summary(self, agent_type: str = None) -> Dict[str, Any]:
        """Get memory summary for specified agent or all agents"""
        try:
            if agent_type:
                if agent_type in self.agents:
                    return {
                        agent_type: self.agents[agent_type].get_memory_summary()
                    }
                else:
                    raise HTTPException(status_code=400, detail=f"Unknown agent type: {agent_type}")
            else:
                # Get memory summary for all agents
                memory_summaries = {}
                for name, agent in self.agents.items():
                    memory_summaries[name] = agent.get_memory_summary()
                return memory_summaries
                
        except Exception as e:
            logger.error(f"Error getting agent memory summary: {str(e)}")
            return {"error": str(e)}
    
    def create_comprehensive_farm_plan(self, farm_details: Dict[str, Any]) -> str:
        """Create a comprehensive farm plan using the orchestrator"""
        try:
            required_fields = ["farm_size", "crop_mix", "location", "farmer_experience", "financial_goals"]
            
            # Validate required fields
            for field in required_fields:
                if field not in farm_details:
                    raise HTTPException(status_code=400, detail=f"Missing required field: {field}")
            
            # Create farm plan using orchestrator
            plan = self.orchestrator._create_farm_plan(
                farm_size=farm_details["farm_size"],
                crop_mix=farm_details["crop_mix"],
                location=farm_details["location"],
                farmer_experience=farm_details["farmer_experience"],
                financial_goals=farm_details["financial_goals"]
            )
            
            return plan
            
        except Exception as e:
            logger.error(f"Error creating farm plan: {str(e)}")
            raise HTTPException(status_code=500, detail=f"Failed to create farm plan: {str(e)}")
    
    def get_system_health(self) -> Dict[str, Any]:
        """Get overall system health status"""
        try:
            health_status = {
                "status": "healthy",
                "agents_initialized": len(self.agents),
                "orchestrator_active": self.orchestrator is not None,
                "configuration": AgentConfig.validate_config(),
                "memory_usage": {}
            }
            
            # Check memory usage for each agent
            for name, agent in self.agents.items():
                try:
                    memory_size = len(agent.memory.chat_memory.messages)
                    health_status["memory_usage"][name] = memory_size
                except Exception as e:
                    health_status["memory_usage"][name] = f"Error: {str(e)}"
            
            # Check for any issues
            if not self.orchestrator:
                health_status["status"] = "degraded"
                health_status["issues"] = ["Orchestrator not initialized"]
            
            return health_status
            
        except Exception as e:
            logger.error(f"Error getting system health: {str(e)}")
            return {
                "status": "unhealthy",
                "error": str(e),
                "agents_initialized": 0
            }
    
    def restart_agents(self) -> Dict[str, Any]:
        """Restart all agents (useful for configuration changes)"""
        try:
            logger.info("Restarting all agents...")
            
            # Clear existing agents
            self.agents.clear()
            self.orchestrator = None
            
            # Reinitialize
            self._initialize_agents()
            
            logger.info("All agents restarted successfully")
            return {
                "success": True,
                "message": "All agents restarted successfully",
                "agents_count": len(self.agents)
            }
            
        except Exception as e:
            logger.error(f"Error restarting agents: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }
