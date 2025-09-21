import sys

sys.dont_write_bytecode = True

from fastapi import FastAPI

from lib import constants
from utils import logging_util as logger

from controllers.auth_controller import router as authRouter

app = FastAPI(title=constants.APP_NAME, version=constants.APP_VERSION)

app.include_router(authRouter)

@app.on_event("startup")
async def startup_event():
    logger.logInfo("Init", "main.py", "Initializing server...")
    logger.logInfo("Init", "main.py", "Initialization complete, ready to serve requests...")

@app.get("/")
def root():
    logger.logInfo("GET", "main.py", "Server entrypoint call")
    return {
        "service": constants.APP_NAME,
        "version": constants.APP_VERSION
    }