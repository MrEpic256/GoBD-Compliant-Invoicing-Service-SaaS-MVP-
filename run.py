#!/usr/bin/env python3
"""
Quick start script for GoBD Invoicing Service
Run this to start the application
"""
import uvicorn

if __name__ == "__main__":
    print("🚀 Starting GoBD-Compliant Invoicing Service...")
    print("📄 Access the application at: http://localhost:8080")
    print("📚 API Documentation at: http://localhost:8080/docs")
    print("\n Press CTRL+C to stop the server\n")
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8080,
        reload=True,
        log_level="info"
    )
