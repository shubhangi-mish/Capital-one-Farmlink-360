"""
Agent API Router - Endpoints for the FarmLink-360 agent system
"""
from fastapi import APIRouter, HTTPException, Depends
from typing import Dict, Any, Optional
from pydantic import BaseModel

from app.services.agent_service import AgentService

router = APIRouter()

# Pydantic models for request/response
class QueryRequest(BaseModel):
    query: str
    agent_type: Optional[str] = "auto"
    context: Optional[Dict[str, Any]] = None

class FarmPlanRequest(BaseModel):
    farm_size: float
    crop_mix: list[str]
    location: str
    farmer_experience: str
    financial_goals: str

class AgentResponse(BaseModel):
    success: bool
    response: Optional[str] = None
    error: Optional[str] = None
    agent_used: str
    timestamp: Optional[str] = None
    agent_service: str = "FarmLink-360"

# Dependency to get agent service
def get_agent_service():
    try:
        return AgentService()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to initialize agent service: {str(e)}")

@router.post("/query", response_model=AgentResponse)
async def process_query(
    request: QueryRequest,
    agent_service: AgentService = Depends(get_agent_service)
):
    """Process a query using the agent system"""
    try:
        result = agent_service.process_query(
            query=request.query,
            agent_type=request.agent_type,
            context=request.context
        )
        
        return AgentResponse(**result)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")

@router.post("/farm-plan")
async def create_farm_plan(
    request: FarmPlanRequest,
    agent_service: AgentService = Depends(get_agent_service)
):
    """Create a comprehensive farm management plan"""
    try:
        farm_details = {
            "farm_size": request.farm_size,
            "crop_mix": request.crop_mix,
            "location": request.location,
            "farmer_experience": request.farmer_experience,
            "financial_goals": request.financial_goals
        }
        
        plan = agent_service.create_comprehensive_farm_plan(farm_details)
        
        return {
            "success": True,
            "farm_plan": plan,
            "farm_details": farm_details,
            "agent_service": "FarmLink-360"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating farm plan: {str(e)}")

@router.get("/agents")
async def get_agents_info(
    agent_type: Optional[str] = None,
    agent_service: AgentService = Depends(get_agent_service)
):
    """Get information about available agents"""
    try:
        return agent_service.get_agent_info(agent_type)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting agent info: {str(e)}")

@router.get("/status")
async def get_agent_status(
    agent_service: AgentService = Depends(get_agent_service)
):
    """Get comprehensive status of all agents"""
    try:
        status = agent_service.get_agent_status()
        return {
            "status": "success",
            "agent_status": status,
            "agent_service": "FarmLink-360"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting agent status: {str(e)}")

@router.get("/health")
async def get_system_health(
    agent_service: AgentService = Depends(get_agent_service)
):
    """Get overall system health status"""
    try:
        health = agent_service.get_system_health()
        return health
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting system health: {str(e)}")

@router.get("/memory")
async def get_memory_summary(
    agent_type: Optional[str] = None,
    agent_service: AgentService = Depends(get_agent_service)
):
    """Get memory summary for agents"""
    try:
        memory = agent_service.get_agent_memory_summary(agent_type)
        return {
            "success": True,
            "memory_summary": memory,
            "agent_service": "FarmLink-360"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting memory summary: {str(e)}")

@router.delete("/memory")
async def clear_agent_memory(
    agent_type: Optional[str] = None,
    agent_service: AgentService = Depends(get_agent_service)
):
    """Clear memory for specified agent or all agents"""
    try:
        agent_service.clear_agent_memory(agent_type)
        return {
            "success": True,
            "message": f"Memory cleared for {'all agents' if agent_type is None else agent_type}",
            "agent_service": "FarmLink-360"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error clearing memory: {str(e)}")

@router.post("/restart")
async def restart_agents(
    agent_service: AgentService = Depends(get_agent_service)
):
    """Restart all agents (useful for configuration changes)"""
    try:
        result = agent_service.restart_agents()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error restarting agents: {str(e)}")

# Example queries endpoint for testing
@router.get("/examples")
async def get_example_queries():
    """Get example queries for testing different agents"""
    examples = {
        "irrigation": [
            "How much water does my wheat crop need during flowering stage?",
            "My soil moisture is 0.25, should I irrigate?",
            "Create an irrigation schedule for my 100-acre corn farm"
        ],
        "pest_control": [
            "I see yellow spots on my tomato leaves, what could this be?",
            "How do I control aphids on my wheat crop?",
            "Create an IPM strategy for my vegetable farm"
        ],
        "market": [
            "What are the current wheat prices in my region?",
            "When is the best time to sell my corn harvest?",
            "Analyze market risks for my crop portfolio"
        ],
        "credit": [
            "Am I eligible for an agricultural loan with my credit score?",
            "How much can I afford to borrow for new equipment?",
            "Create a financial plan for my 200-acre farm"
        ],
        "comprehensive": [
            "Create a comprehensive farm management plan for my 150-acre mixed crop farm",
            "I need an overall strategy for sustainable farming",
            "Help me plan my entire farming year"
        ]
    }
    
    return {
        "examples": examples,
        "usage": "Use these examples to test different agent capabilities",
        "agent_service": "FarmLink-360"
    }

# Quick test endpoint
@router.get("/test")
async def test_agent_system(
    agent_service: AgentService = Depends(get_agent_service)
):
    """Test the agent system with a simple query"""
    try:
        test_query = "What is the water requirement for wheat during flowering stage?"
        result = agent_service.process_query(test_query, "irrigation")
        
        return {
            "success": True,
            "test_query": test_query,
            "result": result,
            "message": "Agent system is working correctly"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "message": "Agent system test failed"
        }
