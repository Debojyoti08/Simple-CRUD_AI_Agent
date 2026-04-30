import uvicorn
import os
from dotenv import load_dotenv
load_dotenv()

def main():
    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", 8000))
    reload = os.getenv("RELOAD", "true").lower() == "true"
    
    uvicorn.run(
        "app.app:app",
        host=host,
        port=port,
        reload=reload
    )
    
if __name__ == "__main__":
    main()