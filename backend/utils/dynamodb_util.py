import os
import boto3
from botocore.exceptions import ClientError
from dotenv import load_dotenv
from lib import constants
from utils import logging_util

load_dotenv()

session = boto3.session.Session(
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    region_name=os.getenv("AWS_DEFAULT_REGION", constants.AWS_REGION)
)

dynamodb = session.resource("dynamodb")

def checkTableExists(tableName):
    try:
        table = dynamodb.Table(tableName)
        table.load()
        logging_util.logInfo("GET", "DynamoDB Table", f"Table '{tableName}' exists.")
        return table
    except ClientError as e:
        if e.response["Error"]["Code"] == "ResourceNotFoundException":
            print(f"⚠️ Table '{tableName}' not found.")
            return None
        else:
            raise

usersTable = checkTableExists(constants.DYNAMODB_USERS_TABLE)
