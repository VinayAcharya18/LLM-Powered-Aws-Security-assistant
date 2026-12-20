# Manual AWS Console deployment

1. Create a private S3 bucket; enable block public access and encryption. Upload the synthetic JSON files under `raw-logs/`.
2. Create three Lambda execution roles with AWSLambdaBasicExecutionRole for CloudWatch logging. Add the matching policy template from `iam-policies/`, replacing YOUR_BUCKET and YOUR_MODEL_ARN with actual values. Configure Lambda trust. For inference profiles, grant the required profile and underlying model permissions.
3. Create three Python Lambda functions and paste the corresponding `lambda_function.py` into each. Set handler to `lambda_function.lambda_handler`. Set SUMMARY_BUCKET to the bucket name for all three. Set MODEL_ID on summarizer and fulfillment to an available Bedrock model supporting Converse. Historical IDs include `meta.llama3-8b-instruct-v1:0` and `anthropic.claude-3-haiku-20240307-v1:0`; availability is not guaranteed. Set SUMMARY_KEY on fulfillment to `summaries/daily_summary.txt`. Set appropriate timeouts (e.g. 60 seconds for inference). Use a current supported Python runtime with a boto3 version supporting Converse.
4. Invoke ingestor manually with `{}` and check `snapshots/daily_snapshot.json` in S3. Invoke summarizer with `{}` and check `summaries/daily_summary.txt`.
5. Create an English Amazon Lex V2 bot, add SecurityQueryIntent and sample utterances from the configuration folder. Associate the fulfillment Lambda with the bot alias/language, enable fulfillment code hook on the intent, grant Lex permission to invoke Lambda, build and test. Ask “List high risk events”.
6. Inspect CloudWatch logs for errors. Never use real sensitive logs without authorization. Delete unused resources to avoid charges.

The sample ingestion is batch/manual. To use real logs, separately configure authorized exports into the raw-logs prefix in JSON format; native VPC Flow Logs text needs conversion. No automatic triggers are required for this demonstration.
