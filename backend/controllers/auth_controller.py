from fastapi import HTTPException, APIRouter
from models.user import User, RegisterRequest
from utils import dynamodb_util as dbUtil, logging_util as logger
from botocore.exceptions import ClientError
from datetime import datetime

router = APIRouter(prefix="/auth")

@router.post("/register")
def userRegistration(req: RegisterRequest):
    try:
        existingUser = dbUtil.usersTable.get_item(Key={"username": req.username})
        if "Item" in existingUser:
            raise HTTPException(status_code=400, detail="Username already exists")
    except ClientError as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    user = User(
        firstName=req.firstName,
        lastName=req.lastName,
        username=req.username,
        email=req.email,
        password=req.password,
        createdAt=datetime.utcnow(),
        updatedAt=datetime.utcnow()
    )

    user.hash_password()

    try:
        dbUtil.usersTable.put_item(Item=user.to_item())
    except ClientError as e:
        raise HTTPException(status_code=500, detail="Failed to create user")
    
    userObj = user.to_item()
    del userObj["password"]

    return {"message": "User registered successfully", "user": userObj}
