import boto3

# AWS Region
REGION = "eu-west-1"  # e.g., 'us-east-1'
INSTANCE_IDS = ["i-048506d17906bb3c9","i-0e2386e4fd97e9408"]  # Replace with your instance IDs

# Create EC2 client
ec2 = boto3.client("ec2", region_name=REGION)

def lambda_handler(event, context):
    action = event.get("action", "stop")  # Default to 'stop' if no action provided
    try:
        if action == "start":
            print(f"Starting instances: {INSTANCE_IDS}")
            response = ec2.start_instances(InstanceIds=INSTANCE_IDS)
            for instance in response["StartingInstances"]:
                print(f"Instance {instance['InstanceId']} state: {instance['CurrentState']['Name']}")
        elif action == "stop":
            print(f"Stopping instances: {INSTANCE_IDS}")
            response = ec2.stop_instances(InstanceIds=INSTANCE_IDS)
            for instance in response["StoppingInstances"]:
                print(f"Instance {instance['InstanceId']} state: {instance['CurrentState']['Name']}")
        else:
            print(f"Invalid action: {action}")
    except Exception as e:
        print(f"Error performing action '{action}' on instances: {e}")
