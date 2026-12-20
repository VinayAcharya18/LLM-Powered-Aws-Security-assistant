import os, json, gzip, boto3
from datetime import datetime, timezone
s3 = boto3.client('s3')

def lambda_handler(event, context):
    bucket = os.environ['SUMMARY_BUCKET']
    events = []
    for page in s3.get_paginator('list_objects_v2').paginate(Bucket=bucket, Prefix='raw-logs/'):
        for obj in page.get('Contents', []):
            key = obj['Key']
            if not key.endswith(('.json', '.json.gz')):
                continue
            data = s3.get_object(Bucket=bucket, Key=key)['Body'].read()
            if key.endswith('.gz'):
                data = gzip.decompress(data)
            value = json.loads(data)
            records = value.get('Records', [value]) if isinstance(value, dict) else value
            events.extend(records)
    snapshot = {'generated_at': datetime.now(timezone.utc).isoformat(), 'events': events}
    s3.put_object(Bucket=bucket, Key='snapshots/daily_snapshot.json', Body=json.dumps(snapshot).encode(), ContentType='application/json')
    return {'events_processed': len(events)}
