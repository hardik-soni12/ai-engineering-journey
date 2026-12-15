import uvicorn
from app.core.config import settings

def main():
    reload = bool(settings.DEBUG)
    uvicorn.run(
        app="app.main:app",
        reload=reload,
    )

if __name__ == '__main__':
    main()