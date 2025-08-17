"""
Irrigation Agent - Handles water management and irrigation advice
"""
from typing import Dict, Any, List
from langchain.tools import Tool
from langchain.schema import HumanMessage

from app.services.base_agent import BaseAgent

class IrrigationAgent(BaseAgent):
    """Agent specialized in irrigation and water management"""
    
    def __init__(self):
        tools = self._create_tools()
        super().__init__("IrrigationAgent", tools)
    
    def _get_system_prompt(self) -> str:
        return """You are an expert irrigation and water management agent for agriculture. 
        Your expertise includes:
        - Soil moisture analysis and monitoring
        - Crop water requirements
        - Irrigation scheduling and optimization
        - Water conservation techniques
        - Drought management strategies
        - Smart irrigation systems
        
        Always provide practical, actionable advice based on scientific principles.
        Consider local climate, soil conditions, and crop types in your recommendations.
        Prioritize water efficiency and sustainability."""
    
    def _get_agent_description(self) -> str:
        return "Expert agent for irrigation advice, water management, and smart farming solutions"
    
    def _create_tools(self) -> List[Tool]:
        """Create tools for the irrigation agent"""
        return [
            Tool(
                name="calculate_water_requirement",
                description="Calculate water requirement for a specific crop based on growth stage and environmental conditions",
                func=self._calculate_water_requirement
            ),
            Tool(
                name="analyze_soil_moisture",
                description="Analyze soil moisture levels and provide irrigation recommendations",
                func=self._analyze_soil_moisture
            ),
            Tool(
                name="optimize_irrigation_schedule",
                description="Create an optimized irrigation schedule based on weather, soil, and crop data",
                func=self._optimize_irrigation_schedule
            ),
            Tool(
                name="assess_water_efficiency",
                description="Assess water use efficiency and suggest improvements",
                func=self._assess_water_efficiency
            )
        ]
    
    def _calculate_water_requirement(self, crop_type: str, growth_stage: str, 
                                   temperature: float, humidity: float, soil_type: str) -> str:
        """Calculate water requirement for crops"""
        # This would integrate with actual agricultural models
        # For now, providing intelligent estimates
        
        base_requirements = {
            "wheat": {"seedling": 2.5, "vegetative": 4.0, "flowering": 5.5, "maturity": 3.0},
            "rice": {"seedling": 3.0, "vegetative": 6.0, "flowering": 8.0, "maturity": 4.0},
            "corn": {"seedling": 2.0, "vegetative": 4.5, "flowering": 6.0, "maturity": 3.5},
            "cotton": {"seedling": 2.5, "vegetative": 4.0, "flowering": 5.5, "maturity": 3.0}
        }
        
        if crop_type.lower() not in base_requirements:
            return f"Unknown crop type: {crop_type}. Please specify a supported crop."
        
        if growth_stage.lower() not in base_requirements[crop_type.lower()]:
            return f"Unknown growth stage: {growth_stage}. Please specify seedling, vegetative, flowering, or maturity."
        
        base_water = base_requirements[crop_type.lower()][growth_stage.lower()]
        
        # Adjust for environmental conditions
        temp_factor = 1 + (temperature - 25) * 0.02  # 2% change per degree C
        humidity_factor = 1 - (humidity - 60) * 0.01  # 1% change per 10% humidity
        
        adjusted_water = base_water * temp_factor * humidity_factor
        
        return f"""Water requirement for {crop_type} at {growth_stage} stage:
        - Base requirement: {base_water:.1f} mm/day
        - Temperature adjustment: {temp_factor:.2f}x
        - Humidity adjustment: {humidity_factor:.2f}x
        - Final recommendation: {adjusted_water:.1f} mm/day
        
        Note: Adjust based on soil type ({soil_type}) and local conditions."""
    
    def _analyze_soil_moisture(self, soil_moisture: float, soil_type: str, 
                              crop_type: str, depth: float) -> str:
        """Analyze soil moisture and provide recommendations"""
        moisture_status = "adequate"
        if soil_moisture < 0.3:
            moisture_status = "low - irrigation needed"
        elif soil_moisture > 0.8:
            moisture_status = "high - reduce irrigation"
        
        recommendations = []
        if moisture_status == "low - irrigation needed":
            recommendations.append("Schedule irrigation within 24-48 hours")
            recommendations.append("Consider deep watering to encourage root growth")
        elif moisture_status == "high - reduce irrigation":
            recommendations.append("Skip next scheduled irrigation")
            recommendations.append("Monitor for drainage issues")
        else:
            recommendations.append("Maintain current irrigation schedule")
            recommendations.append("Monitor weather forecasts for adjustments")
        
        return f"""Soil moisture analysis:
        - Current moisture: {soil_moisture:.2f} ({moisture_status})
        - Soil type: {soil_type}
        - Crop: {crop_type}
        - Depth: {depth} cm
        
        Recommendations:
        {chr(10).join(f'- {rec}' for rec in recommendations)}"""
    
    def _optimize_irrigation_schedule(self, weather_forecast: str, crop_stage: str, 
                                    soil_conditions: str, water_availability: str) -> str:
        """Create optimized irrigation schedule"""
        return f"""Optimized irrigation schedule based on:
        - Weather forecast: {weather_forecast}
        - Crop stage: {crop_stage}
        - Soil conditions: {soil_conditions}
        - Water availability: {water_availability}
        
        Recommended schedule:
        - Morning irrigation (6-8 AM) for optimal water efficiency
        - Adjust frequency based on weather conditions
        - Monitor soil moisture before each irrigation
        - Use smart sensors for precision irrigation
        
        This schedule optimizes water use while maintaining crop health."""
    
    def _assess_water_efficiency(self, current_usage: float, crop_yield: float, 
                               irrigation_method: str) -> str:
        """Assess water use efficiency and suggest improvements"""
        efficiency_score = crop_yield / current_usage if current_usage > 0 else 0
        
        improvements = []
        if irrigation_method.lower() == "flood":
            improvements.append("Consider drip irrigation for 30-50% water savings")
        elif irrigation_method.lower() == "sprinkler":
            improvements.append("Optimize timing to reduce evaporation losses")
        
        improvements.append("Implement soil moisture sensors for precision irrigation")
        improvements.append("Use mulching to reduce soil evaporation")
        
        return f"""Water efficiency assessment:
        - Current usage: {current_usage:.1f} mm
        - Crop yield: {crop_yield:.1f} tons/ha
        - Efficiency score: {efficiency_score:.2f}
        - Irrigation method: {irrigation_method}
        
        Improvement suggestions:
        {chr(10).join(f'- {imp}' for imp in improvements)}"""
    
    def process_irrigation_query(self, query: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Process irrigation-specific queries with enhanced context"""
        # Add irrigation-specific context
        if context:
            context["agent_type"] = "irrigation"
            context["specialization"] = "water_management"
        
        return self.process_query(query, context)
