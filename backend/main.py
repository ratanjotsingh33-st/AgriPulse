from fastapi import FastAPI
from .database import engine, Base

# Import all route modules
from .routes import auths, pred, plot, metrics

# Create database tables if they don't exist
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AgriPulse API", description="Hyper-Local Crop Intelligence System")

app.include_router(auths.router)
app.include_router(plot.router)         
app.include_router(metrics.router)       
app.include_router(pred.router)

@app.get("/")
def root():
    return {"message": "Welcome to AgriPulse Intelligence System"}