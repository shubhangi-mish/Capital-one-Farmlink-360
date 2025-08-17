#!/usr/bin/env python3
"""
FarmLink-360 Backend Startup Script
Run this file to start the FarmLink-360 backend server
"""

import uvicorn

if __name__ == "__main__":
    print("🚀 Starting FarmLink-360 Backend Server...")
    print("📍 Server will be available at: http://localhost:8000")
    print("📚 API Documentation: http://localhost:8000/docs")
    print("🔍 Health Check: http://localhost:8000/health")
    print("\n" + "="*50)
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
