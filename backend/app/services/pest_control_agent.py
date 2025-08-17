"""
Pest Control Agent - Handles disease identification and pest management
"""
from typing import Dict, Any, List
from langchain.tools import Tool

from app.services.base_agent import BaseAgent

class PestControlAgent(BaseAgent):
    """Agent specialized in pest control and disease management"""
    
    def __init__(self):
        tools = self._create_tools()
        super().__init__("PestControlAgent", tools)
    
    def _get_system_prompt(self) -> str:
        return """You are an expert pest control and plant disease management agent for agriculture. 
        Your expertise includes:
        - Plant disease identification and diagnosis
        - Pest lifecycle and behavior analysis
        - Integrated Pest Management (IPM) strategies
        - Organic and chemical control methods
        - Preventive measures and monitoring
        - Resistance management strategies
        
        Always prioritize sustainable and environmentally friendly solutions.
        Consider the economic threshold for pest control decisions.
        Provide both immediate and long-term management strategies."""
    
    def _get_agent_description(self) -> str:
        return "Expert agent for pest identification, disease diagnosis, and integrated pest management"
    
    def _create_tools(self) -> List[Tool]:
        """Create tools for the pest control agent"""
        return [
            Tool(
                name="identify_pest_disease",
                description="Identify pests or diseases based on symptoms and plant characteristics",
                func=self._identify_pest_disease
            ),
            Tool(
                name="assess_infestation_level",
                description="Assess the severity of pest infestation and recommend control measures",
                func=self._assess_infestation_level
            ),
            Tool(
                name="recommend_control_methods",
                description="Recommend appropriate control methods based on pest type and infestation level",
                func=self._recommend_control_methods
            ),
            Tool(
                name="create_ipm_strategy",
                description="Create an Integrated Pest Management strategy for long-term pest control",
                func=self._create_ipm_strategy
            ),
            Tool(
                name="monitor_pest_population",
                description="Provide guidance on monitoring pest populations and setting action thresholds",
                func=self._monitor_pest_population
            )
        ]
    
    def _identify_pest_disease(self, symptoms: str, plant_type: str, 
                              affected_parts: str, environmental_conditions: str) -> str:
        """Identify pests or diseases based on symptoms"""
        # This would integrate with actual plant pathology databases
        # For now, providing intelligent identification based on common symptoms
        
        common_issues = {
            "yellowing leaves": {
                "possible_causes": ["nitrogen deficiency", "overwatering", "root rot", "aphid infestation"],
                "diagnostic_questions": ["Are the yellow leaves at the bottom or top?", "Is the soil consistently wet?"]
            },
            "brown spots": {
                "possible_causes": ["fungal disease", "bacterial infection", "sunburn", "nutrient deficiency"],
                "diagnostic_questions": ["Are the spots circular or irregular?", "Do they have a yellow halo?"]
            },
            "wilting": {
                "possible_causes": ["underwatering", "root damage", "vascular disease", "heat stress"],
                "diagnostic_questions": ["Does the plant recover at night?", "Is the soil dry or wet?"]
            },
            "holes in leaves": {
                "possible_causes": ["caterpillars", "beetles", "slugs", "mechanical damage"],
                "diagnostic_questions": ["Are the holes clean or ragged?", "Do you see any insects?"]
            }
        }
        
        analysis = f"""Pest/Disease Analysis for {plant_type}:
        - Symptoms: {symptoms}
        - Affected parts: {affected_parts}
        - Environmental conditions: {environmental_conditions}
        
        Preliminary assessment:"""
        
        for symptom, info in common_issues.items():
            if symptom.lower() in symptoms.lower():
                analysis += f"\n\nSymptom: {symptom}"
                analysis += f"\nPossible causes: {', '.join(info['possible_causes'])}"
                analysis += f"\nDiagnostic questions: {', '.join(info['diagnostic_questions'])}"
        
        analysis += "\n\nRecommendation: Take clear photos and consider consulting a local extension service for definitive diagnosis."
        
        return analysis
    
    def _assess_infestation_level(self, pest_type: str, damage_percentage: float, 
                                 plant_growth_stage: str, crop_value: float) -> str:
        """Assess infestation severity and recommend action"""
        severity = "low"
        action_threshold = 0.05  # 5% damage threshold
        
        if damage_percentage > 0.20:
            severity = "high"
            action_threshold = 0.10
        elif damage_percentage > 0.10:
            severity = "moderate"
            action_threshold = 0.07
        
        economic_impact = damage_percentage * crop_value
        
        recommendations = []
        if severity == "high":
            recommendations.append("Immediate control measures required")
            recommendations.append("Consider chemical control if other methods fail")
        elif severity == "moderate":
            recommendations.append("Implement control measures within 48 hours")
            recommendations.append("Monitor closely for population changes")
        else:
            recommendations.append("Continue monitoring")
            recommendations.append("Implement preventive measures")
        
        return f"""Infestation Assessment:
        - Pest type: {pest_type}
        - Damage level: {damage_percentage:.1%} ({severity})
        - Plant stage: {plant_growth_stage}
        - Economic impact: ${economic_impact:.2f}
        - Action threshold: {action_threshold:.1%}
        
        Recommendations:
        {chr(10).join(f'- {rec}' for rec in recommendations)}"""
    
    def _recommend_control_methods(self, pest_type: str, infestation_level: str, 
                                 crop_type: str, organic_preference: bool) -> str:
        """Recommend appropriate control methods"""
        control_methods = {
            "aphids": {
                "organic": ["neem oil", "insecticidal soap", "beneficial insects (ladybugs)"],
                "chemical": ["imidacloprid", "acetamiprid"],
                "cultural": ["remove affected leaves", "improve air circulation"]
            },
            "caterpillars": {
                "organic": ["Bacillus thuringiensis (Bt)", "hand picking", "beneficial nematodes"],
                "chemical": ["spinosad", "carbaryl"],
                "cultural": ["crop rotation", "early planting"]
            },
            "fungal_diseases": {
                "organic": ["copper fungicides", "baking soda solution", "improved drainage"],
                "chemical": ["chlorothalonil", "mancozeb"],
                "cultural": ["proper spacing", "avoid overhead watering"]
            }
        }
        
        if pest_type.lower() not in control_methods:
            pest_type = "general"
            control_methods["general"] = {
                "organic": ["neem oil", "insecticidal soap", "beneficial insects"],
                "chemical": ["appropriate pesticide for pest type"],
                "cultural": ["crop rotation", "proper spacing", "sanitation"]
            }
        
        methods = control_methods[pest_type.lower()]
        
        recommendation = f"""Control Method Recommendations for {pest_type}:
        - Infestation level: {infestation_level}
        - Crop: {crop_type}
        - Preference: {'Organic' if organic_preference else 'Chemical allowed'}
        
        Recommended approach:"""
        
        if organic_preference:
            recommendation += f"\n\nPrimary methods (Organic):"
            for method in methods["organic"]:
                recommendation += f"\n- {method}"
            recommendation += f"\n\nCultural practices:"
            for method in methods["cultural"]:
                recommendation += f"\n- {method}"
        else:
            recommendation += f"\n\nIntegrated approach:"
            recommendation += f"\n- Start with organic methods"
            recommendation += f"\n- Escalate to chemical if needed"
            recommendation += f"\n- Always follow label instructions"
        
        return recommendation
    
    def _create_ipm_strategy(self, crop_type: str, common_pests: List[str], 
                            growing_season: str, farm_size: str) -> str:
        """Create an Integrated Pest Management strategy"""
        ipm_components = [
            "Prevention: Crop rotation, resistant varieties, proper spacing",
            "Monitoring: Regular scouting, pheromone traps, weather monitoring",
            "Identification: Accurate pest and disease identification",
            "Action thresholds: Economic injury levels for treatment decisions",
            "Control methods: Cultural, biological, mechanical, chemical",
            "Evaluation: Assess effectiveness and adjust strategies"
        ]
        
        seasonal_strategies = {
            "spring": "Focus on prevention and early detection",
            "summer": "Intensive monitoring and rapid response",
            "fall": "Cleanup and preparation for next season",
            "winter": "Planning and equipment maintenance"
        }
        
        strategy = f"""Integrated Pest Management Strategy for {crop_type}:
        - Farm size: {farm_size}
        - Growing season: {growing_season}
        - Common pests: {', '.join(common_pests)}
        
        IPM Components:
        {chr(10).join(f'{i+1}. {component}' for i, component in enumerate(ipm_components))}
        
        Seasonal Focus:
        - {growing_season.capitalize()}: {seasonal_strategies.get(growing_season.lower(), 'General monitoring')}
        
        Implementation Timeline:
        - Week 1-2: Establish monitoring protocols
        - Week 3-4: Implement preventive measures
        - Ongoing: Daily monitoring and weekly strategy review
        - Monthly: Comprehensive strategy evaluation"""
        
        return strategy
    
    def _monitor_pest_population(self, pest_type: str, monitoring_method: str, 
                                action_threshold: float, sampling_frequency: str) -> str:
        """Provide guidance on pest monitoring"""
        monitoring_protocols = {
            "visual_inspection": "Check 10-20 plants per field quadrant",
            "sticky_traps": "Place 1 trap per 100 square meters",
            "pheromone_traps": "Use 1 trap per 2-5 acres",
            "soil_samples": "Take 5-10 samples per field"
        }
        
        protocol = monitoring_protocols.get(monitoring_method.lower(), "Standard visual inspection")
        
        return f"""Pest Monitoring Protocol for {pest_type}:
        - Monitoring method: {monitoring_method}
        - Action threshold: {action_threshold:.1%}
        - Sampling frequency: {sampling_frequency}
        
        Monitoring Protocol:
        {protocol}
        
        Data Collection:
        - Record pest counts, damage levels, and environmental conditions
        - Use consistent sampling locations and methods
        - Document weather conditions during monitoring
        
        Action Triggers:
        - When pest population exceeds {action_threshold:.1%} threshold
        - When damage is visible on >10% of plants
        - When rapid population increase is observed
        
        Record Keeping:
        - Maintain monitoring logs with dates and observations
        - Track control method effectiveness
        - Document weather patterns and pest outbreaks"""
    
    def process_pest_query(self, query: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Process pest control-specific queries with enhanced context"""
        # Add pest control-specific context
        if context:
            context["agent_type"] = "pest_control"
            context["specialization"] = "disease_management"
        
        return self.process_query(query, context)
