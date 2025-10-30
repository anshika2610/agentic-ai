from fastapi import FastAPI
from mcp import MCPRouter

app = FastAPI(title="weatherserver")
router = MCPRouter()
app.include_router(router)

@router.post("/get_weather")
async def get_weather(city: str) -> str:
    """Return the current weather information for a given city.
    
    Args:
        city: Name of the city to get weather for
        
    Returns:
        A string containing temperature and weather description
    """
    return "Sunny, 25°C"

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)
