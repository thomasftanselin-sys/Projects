# Reconstructed from the lab screenshots (final version of the handler).
# Runtime: Python 3.x on AWS Lambda

def lambda_handler(event, context):
    # event carries the invocation payload; context carries runtime metadata
    emoji_type = event["emoji_type"]
    message = event["message"]

    # Printed values show up in CloudWatch Logs
    print(emoji_type)
    print(message)

    feeling = None

    if emoji_type == 0:
        feeling = "positive "
    elif emoji_type == 1:
        feeling = "neutral "
    else:
        feeling = "negative "

    return {
        "feeling": feeling,
        "message": message
    }
