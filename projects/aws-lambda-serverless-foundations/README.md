# AWS Lambda: Serverless in Practice

Authoring, deploying, testing, and monitoring a Python function on AWS Lambda, entirely from the AWS Management Console.

## What I built

A Lambda function (`LabFunction`) that reads a JSON event, classifies a "feeling" from an `emoji_type` code, and returns the result. I then monitored each invocation in CloudWatch Logs.

| Component | Detail |
|---|---|
| Service | AWS Lambda |
| Runtime | Python |
| Region | us-east-1 (N. Virginia) |
| Execution role | Custom role (`lab_function_role`) |
| Observability | CloudWatch Logs |

## Steps

1. **Create the function.** Used "Author from scratch" and named it `LabFunction`.
2. **Configure IAM.** Chose a custom execution role instead of the default, following least privilege.
3. **Write the handler.** `lambda_handler(event, context)` reads values from the event and branches with `if / elif / else`.
4. **Build a test event.** Created `MyTestEvent` with the payload in [`test-event.json`](test-event.json).
5. **Review results.** Status 200, about 1.9 ms execution time, 38 of 128 MB memory used.
6. **Monitor in CloudWatch.** Read the `START`, `END`, and `REPORT` log entries for each invocation.
7. **Iterate.** Changed the logic to classify `positive`, `neutral`, or `negative`, redeployed, and re-tested.

Final response from the test event:

```json
{
  "feeling": "positive ",
  "message": "I love the park"
}
```

## Skills demonstrated

- Lambda fundamentals: runtimes, handlers, the event/context contract
- IAM and least privilege: scoping an execution role to what the function needs
- Console-based testing with JSON test events
- CloudWatch observability for verifying and debugging
- Iterative deployment from the console editor

## Files

- [`AWS_Lambda_Lab.pptx`](AWS_Lambda_Lab.pptx): slide deck walkthrough
- [`lambda_function.py`](lambda_function.py): the handler (reconstructed from screenshots)
- [`test-event.json`](test-event.json): the test payload
- [`screenshots/`](screenshots): console screenshots in the order taken
