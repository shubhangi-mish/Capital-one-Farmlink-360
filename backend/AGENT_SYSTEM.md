# 🚀 FarmLink-360 Agent System Architecture

## Overview

FarmLink-360 uses a sophisticated **LangChain-based agent orchestration system** that provides intelligent, specialized agricultural advice through multiple AI agents working together.

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Orchestrator Agent                       │
│              (Master Coordinator)                          │
└─────────────────┬───────────────────────────────────────────┘
                  │
    ┌─────────────┼─────────────┐
    │             │             │
┌───▼───┐   ┌───▼───┐   ┌───▼───┐
│Irrig. │   │ Pest  │   │Market │   ┌───┐
│Agent  │   │Control│   │Agent  │   │...│
└───────┘   │Agent  │   └───────┘   └───┘
            └───────┘
```

## 🤖 Agent Types

### 1. **Orchestrator Agent** (Master)
- **Role**: Coordinates all other agents
- **Capabilities**: 
  - Intelligent query routing
  - Multi-agent consultation
  - Response synthesis
  - Complex query handling

### 2. **Irrigation Agent**
- **Specialization**: Water management & irrigation
- **Tools**:
  - Water requirement calculation
  - Soil moisture analysis
  - Irrigation scheduling
  - Water efficiency assessment

### 3. **Pest Control Agent**
- **Specialization**: Disease & pest management
- **Tools**:
  - Pest/disease identification
  - Infestation assessment
  - Control method recommendations
  - IPM strategy creation

### 4. **Market Agent**
- **Specialization**: Market analysis & optimization
- **Tools**:
  - Market trend analysis
  - Selling timing optimization
  - Risk assessment
  - Transport cost calculation

### 5. **Credit Agent**
- **Specialization**: Financial planning & loans
- **Tools**:
  - Credit eligibility assessment
  - Loan affordability calculation
  - Financial planning
  - Investment analysis

## 🔧 Configuration

### Environment Variables
```bash
# OpenAI Configuration
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-3.5-turbo
OPENAI_TEMPERATURE=0.1
OPENAI_MAX_TOKENS=2000

# Agent Settings
AGENT_TIMEOUT=300
MAX_ITERATIONS=10
MEMORY_SIZE=1000
```

### Setup
1. Copy `.env.example` to `.env`
2. Add your OpenAI API key
3. Install dependencies: `pip install -r requirements.txt`
4. Start the server: `python run.py`

## 📡 API Endpoints

### Core Agent Endpoints

#### Process Query
```http
POST /api/agents/query
{
  "query": "How much water does my wheat need?",
  "agent_type": "auto",
  "context": {"farm_size": 100, "location": "Kansas"}
}
```

#### Create Farm Plan
```http
POST /api/agents/farm-plan
{
  "farm_size": 150,
  "crop_mix": ["wheat", "corn", "soybeans"],
  "location": "Midwest",
  "farmer_experience": "experienced",
  "financial_goals": "profitability and sustainability"
}
```

#### System Management
- `GET /api/agents/agents` - Get agent information
- `GET /api/agents/status` - Get system status
- `GET /api/agents/health` - Health check
- `GET /api/agents/memory` - Memory summary
- `DELETE /api/agents/memory` - Clear memory
- `POST /api/agents/restart` - Restart agents

## 💡 Usage Examples

### Simple Queries
```python
# Single agent query
response = agent_service.process_query(
    "How much water does wheat need during flowering?",
    agent_type="irrigation"
)
```

### Complex Queries
```python
# Multi-agent consultation
response = agent_service.process_query(
    "Create a comprehensive farm plan for my 200-acre farm",
    agent_type="orchestrator"
)
```

### Direct Agent Access
```python
# Access specific agent
irrigation_agent = agent_service.agents["irrigation"]
result = irrigation_agent.process_query("Analyze my soil moisture")
```

## 🧠 How It Works

### 1. **Query Processing Flow**
```
Farmer Query → Orchestrator → Route to Specialized Agent → Process → Return Response
```

### 2. **Intelligent Routing**
- **Keyword Detection**: Analyzes query content
- **Agent Selection**: Chooses most appropriate agent
- **Context Awareness**: Considers farm details and history

### 3. **Multi-Agent Coordination**
- **Complex Queries**: Automatically involve multiple agents
- **Response Synthesis**: Combines insights from different domains
- **Conflict Resolution**: Harmonizes recommendations

### 4. **Memory Management**
- **Conversation History**: Maintains context across interactions
- **Learning**: Improves responses based on previous interactions
- **Personalization**: Adapts to individual farmer preferences

## 🚀 Advanced Features

### **Tool Integration**
Each agent has specialized tools:
- **Irrigation**: Water calculators, soil analyzers
- **Pest Control**: Disease identifiers, IPM planners
- **Market**: Price analyzers, risk assessors
- **Credit**: Financial calculators, loan evaluators

### **Context Awareness**
- Farm size and location
- Crop types and growth stages
- Weather conditions
- Financial situation
- Previous recommendations

### **Adaptive Responses**
- Adjusts based on farmer experience level
- Considers local conditions and regulations
- Provides both immediate and long-term advice

## 🔍 Testing the System

### Quick Test
```bash
curl http://localhost:8000/api/agents/test
```

### Example Queries
```bash
# Get example queries
curl http://localhost:8000/api/agents/examples

# Test irrigation agent
curl -X POST http://localhost:8000/api/agents/query \
  -H "Content-Type: application/json" \
  -d '{"query": "How much water does wheat need?", "agent_type": "irrigation"}'
```

## 📊 Monitoring & Health

### System Health
```bash
curl http://localhost:8000/api/agents/health
```

### Agent Status
```bash
curl http://localhost:8000/api/agents/status
```

### Memory Usage
```bash
curl http://localhost:8000/api/agents/memory
```

## 🛠️ Troubleshooting

### Common Issues

1. **OpenAI API Key Missing**
   - Check `.env` file
   - Verify API key is valid

2. **Agent Initialization Failed**
   - Check dependencies installation
   - Verify LangChain version compatibility

3. **Memory Issues**
   - Clear agent memory: `DELETE /api/agents/memory`
   - Restart agents: `POST /api/agents/restart`

### Debug Mode
Set `LOG_LEVEL=DEBUG` in `.env` for detailed logging.

## 🔮 Future Enhancements

- **Multi-language Support**: Hindi, Spanish, French
- **Voice Integration**: Speech-to-text and text-to-speech
- **Image Analysis**: Plant disease identification from photos
- **Weather Integration**: Real-time weather data
- **IoT Integration**: Sensor data from farm equipment
- **Blockchain**: Secure farm data and transactions

## 📚 Additional Resources

- [LangChain Documentation](https://python.langchain.com/)
- [OpenAI API Reference](https://platform.openai.com/docs/api-reference)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)

---

**FarmLink-360 Agent System** - Transforming agriculture through intelligent AI agents! 🌾🤖
