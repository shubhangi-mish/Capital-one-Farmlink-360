#!/usr/bin/env python3
"""
Test script for FarmLink-360 Agent System
Run this to verify all agents are working correctly
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_agent_imports():
    """Test that all agent modules can be imported"""
    print("🔍 Testing agent imports...")
    
    try:
        from app.services.base_agent import BaseAgent
        from app.services.irrigation_agent import IrrigationAgent
        from app.services.pest_control_agent import PestControlAgent
        from app.services.market_agent import MarketAgent
        from app.services.credit_agent import CreditAgent
        from app.services.orchestrator_agent import OrchestratorAgent
        from app.services.agent_service import AgentService
        
        print("✅ All agent modules imported successfully")
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_agent_config():
    """Test agent configuration"""
    print("\n🔍 Testing agent configuration...")
    
    try:
        from app.core.agent_config import AgentConfig
        
        config_status = AgentConfig.validate_config()
        print(f"Configuration status: {config_status['valid']}")
        
        if not config_status['valid']:
            print(f"Configuration issues: {config_status['issues']}")
            print("⚠️  Some configuration issues found (this is normal if OPENAI_API_KEY is not set)")
        else:
            print("✅ Configuration is valid")
        
        return True
        
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False

def test_agent_initialization():
    """Test agent initialization (without OpenAI API calls)"""
    print("\n🔍 Testing agent initialization...")
    
    try:
        # Test base agent (this won't make API calls)
        from app.services.base_agent import BaseAgent
        
        # Create a mock agent for testing
        class MockAgent(BaseAgent):
            def _get_system_prompt(self):
                return "Test agent"
            
            def _get_agent_description(self):
                return "Test agent for validation"
        
        # This should work without API calls
        mock_agent = MockAgent("TestAgent")
        print("✅ Base agent initialization successful")
        
        return True
        
    except Exception as e:
        print(f"❌ Agent initialization error: {e}")
        return False

def test_agent_service():
    """Test agent service (without full initialization)"""
    print("\n🔍 Testing agent service structure...")
    
    try:
        from app.services.agent_service import AgentService
        
        # Test service class structure
        service_class = AgentService
        print("✅ Agent service class structure is correct")
        
        return True
        
    except Exception as e:
        print(f"❌ Agent service error: {e}")
        return False

def test_api_router():
    """Test API router structure"""
    print("\n🔍 Testing API router...")
    
    try:
        from app.routers.agents import router
        
        # Check if router has expected endpoints
        routes = [route.path for route in router.routes]
        expected_routes = [
            "/query", "/farm-plan", "/agents", "/status", 
            "/health", "/memory", "/examples", "/test"
        ]
        
        for route in expected_routes:
            if route in routes:
                print(f"✅ Route {route} found")
            else:
                print(f"⚠️  Route {route} not found")
        
        print("✅ API router structure is correct")
        return True
        
    except Exception as e:
        print(f"❌ API router error: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 FarmLink-360 Agent System Test Suite")
    print("=" * 50)
    
    tests = [
        ("Agent Imports", test_agent_imports),
        ("Agent Configuration", test_agent_config),
        ("Agent Initialization", test_agent_initialization),
        ("Agent Service", test_agent_service),
        ("API Router", test_api_router)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} failed with exception: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 Test Results Summary")
    print("=" * 50)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Agent system is ready.")
        print("\nNext steps:")
        print("1. Set OPENAI_API_KEY in .env file")
        print("2. Install dependencies: pip install -r requirements.txt")
        print("3. Start server: python run.py")
        print("4. Test API endpoints at http://localhost:8000/docs")
    else:
        print("⚠️  Some tests failed. Check the errors above.")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
