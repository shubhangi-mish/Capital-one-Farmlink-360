"""
Base Agent Class for LangChain Agents
"""
from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain_openai import ChatOpenAI
from langchain.schema import BaseMessage, HumanMessage
from langchain.memory import ConversationBufferMemory
from langchain.tools import BaseTool
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

from app.core.agent_config import AgentConfig

class BaseAgent(ABC):
    """Base class for all FarmLink-360 agents"""
    
    def __init__(self, agent_name: str, tools: List[BaseTool] = None):
        self.agent_name = agent_name
        self.tools = tools or []
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            max_token_limit=AgentConfig.MEMORY_SIZE
        )
        self.llm = None
        self.agent_executor = None
        self.prompt_template = None
        self._initialize_agent()
    
    def _initialize_agent(self):
        """Initialize the LangChain agent"""
        # Initialize LLM
        self.llm = ChatOpenAI(
            model=AgentConfig.OPENAI_MODEL,
            temperature=AgentConfig.OPENAI_TEMPERATURE,
            max_tokens=AgentConfig.OPENAI_MAX_TOKENS,
            openai_api_key=AgentConfig.OPENAI_API_KEY
        )
        
        # Create prompt template
        self.prompt_template = self._create_prompt_template()
        
        # Create agent
        if self.tools:
            self.agent_executor = create_openai_functions_agent(
                llm=self.llm,
                tools=self.tools,
                prompt=self.prompt_template
            )
        else:
            # Simple chat agent without tools
            self.agent_executor = self._create_simple_agent()
    
    def _create_prompt_template(self) -> ChatPromptTemplate:
        """Create the prompt template for the agent"""
        return ChatPromptTemplate.from_messages([
            ("system", self._get_system_prompt()),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])
    
    def _create_simple_agent(self):
        """Create a simple agent without tools"""
        prompt = ChatPromptTemplate.from_messages([
            ("system", self._get_system_prompt()),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{input}")
        ])
        
        chain = prompt | self.llm | StrOutputParser()
        return chain
    
    @abstractmethod
    def _get_system_prompt(self) -> str:
        """Return the system prompt for this agent"""
        pass
    
    @abstractmethod
    def _get_agent_description(self) -> str:
        """Return a description of what this agent does"""
        pass
    
    def process_query(self, query: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Process a query using the agent"""
        try:
            # Add context to memory if provided
            if context:
                self.memory.chat_memory.add_user_message(f"Context: {context}")
            
            # Add query to memory
            self.memory.chat_memory.add_user_message(query)
            
            # Process with agent
            if self.tools:
                # Agent with tools
                result = self.agent_executor.invoke({
                    "input": query,
                    "chat_history": self.memory.chat_memory.messages
                })
                response = result.get("output", "No response generated")
            else:
                # Simple agent
                result = self.agent_executor.invoke({
                    "input": query,
                    "chat_history": self.memory.chat_memory.messages
                })
                response = result
            
            # Add response to memory
            self.memory.chat_memory.add_ai_message(response)
            
            return {
                "success": True,
                "agent": self.agent_name,
                "response": response,
                "context": context,
                "timestamp": self._get_timestamp()
            }
            
        except Exception as e:
            return {
                "success": False,
                "agent": self.agent_name,
                "error": str(e),
                "query": query,
                "context": context,
                "timestamp": self._get_timestamp()
            }
    
    def add_tool(self, tool: BaseTool):
        """Add a tool to the agent"""
        self.tools.append(tool)
        self._initialize_agent()  # Reinitialize with new tools
    
    def get_memory_summary(self) -> str:
        """Get a summary of the agent's memory"""
        messages = self.memory.chat_memory.messages
        if not messages:
            return "No conversation history"
        
        # Get last few messages for context
        recent_messages = messages[-5:] if len(messages) > 5 else messages
        summary = f"Recent conversation ({len(recent_messages)} messages):\n"
        
        for msg in recent_messages:
            if isinstance(msg, HumanMessage):
                summary += f"User: {msg.content[:100]}...\n"
            else:
                summary += f"Agent: {msg.content[:100]}...\n"
        
        return summary
    
    def clear_memory(self):
        """Clear the agent's memory"""
        self.memory.clear()
    
    def _get_timestamp(self) -> str:
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().isoformat()
    
    def get_agent_info(self) -> Dict[str, Any]:
        """Get information about this agent"""
        return {
            "name": self.agent_name,
            "description": self._get_agent_description(),
            "tools": [tool.name for tool in self.tools],
            "memory_size": len(self.memory.chat_memory.messages),
            "llm_model": AgentConfig.OPENAI_MODEL,
            "temperature": AgentConfig.OPENAI_TEMPERATURE
        }
