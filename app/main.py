from fastapi import FastAPI

app = FastAPI(
    title="ProjectFlow API",
    description="A project and task management REST API",
    version="1.0.0"
)


@app.get("/")
def root():
    return {"message": "Welcome to ProjectFlow API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/info")
def project_info():
    return {"project": "ProjectFlow API", "version": "1.0.0", "environment": "development", "database": "PostgreSQL"}