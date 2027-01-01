"""Install read-only, time-limited object links without logging their values."""

import json
import os
import subprocess
from pathlib import Path


def links():
    import boto3
    from botocore.config import Config

    client = boto3.client(
        "s3", region_name="auto", endpoint_url=os.environ["R2_ENDPOINT"],
        aws_access_key_id=os.environ["R2_ACCESS_KEY_ID"],
        aws_secret_access_key=os.environ["R2_SECRET_ACCESS_KEY"],
        config=Config(signature_version="s3v4", s3={"addressing_style": "path"}),
    )
    for row in json.loads(Path("inventory.json").read_text()):
        code = row["county_code"]
        key = f"us/county/{code}/fdor/{row['projection_sha256']}/florida-{code}.parquet"
        url = client.generate_presigned_url(
            "get_object", Params={"Bucket": "geocoder-work", "Key": key}, ExpiresIn=3600
        )
        yield f"PTO_{code}", url


if __name__ == "__main__":
    subprocess.run(
        ["gh", "secret", "set", "PTO_INPUTS", "--repo", "queria-io/dataset-floridarevenue"],
        input="\n".join(f"{key}={value}" for key, value in links()),
        text=True, check=True,
    )
