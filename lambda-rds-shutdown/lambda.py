import boto3

def lambda_handler(event, context):
    # Define region + DBs for this Lambda
    region = "af-south-1"  # For Stockholm, deploy another Lambda with "eu-north-1"
    db_instances = [
        "activities-prod",
        "transaction-service-db-prod",
        "user-service-prod"
    ]

    rds = boto3.client("rds", region_name=region)

    for db in db_instances:
        try:
            # Get current status first (avoid unnecessary API calls)
            response = rds.describe_db_instances(DBInstanceIdentifier=db)
            status = response["DBInstances"][0]["DBInstanceStatus"]

            if status == "available":
                rds.stop_db_instance(DBInstanceIdentifier=db)
                print(f"Stopping RDS instance: {db} in {region}")
            else:
                print(f"Skipped {db} in {region}, current status: {status}")

        except Exception as e:
            print(f"Error stopping {db} in {region}: {e}")