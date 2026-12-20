import argparse
import os
import requests
from dotenv import load_dotenv

load_dotenv()
GH_TOKEN = os.environ["GITHUB_TOKEN"]
REPO = os.environ["GITHUB_REPO"]

parser = argparse.ArgumentParser()
parser.add_argument("--title", required=True)
parser.add_argument("--body", default="")
args = parser.parse_args()

resp = requests.post(
    f"https://api.github.com/repos/{REPO}/issues",
    headers={
        "Authorization": f"Bearer {GH_TOKEN}",
        "Accept": "application/vnd.github+json",
    },
    json={"title": args.title, "body": args.body},
)
if not resp.ok:
    print(f"建立 issue 失敗：{resp.status_code} {resp.text}")
    raise SystemExit(1)
print(resp.json()["html_url"])