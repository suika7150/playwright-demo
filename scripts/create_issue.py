import argparse
import os
import requests
from dotenv import load_dotenv

load_dotenv()
GH_TOKEN = os.environ["GITHUB_TOKEN"]
REPO = os.environ["GITHUB_REPO"]

parser = argparse.ArgumentParser()
parser.add_argument("--title", required=True) # Issue 標題
parser.add_argument("--body", default="") # Issue 內容
parser.add_argument("--body-file") # 內容改成從檔案讀
args = parser.parse_args() # 選項整理，存進 args
body = args.body
# 如果有給 --body-file，就打開那個檔案，把整份文字讀出來，覆蓋掉 body
if args.body_file:
    with open(args.body_file, encoding="utf-8") as f:
        body = f.read()

# 送出請求
resp = requests.post(
    f"https://api.github.com/repos/{REPO}/issues",
    headers={
        "Authorization": f"Bearer {GH_TOKEN}",
        "Accept": "application/vnd.github+json",
    },
    json={"title": args.title, "body": body},
)
# 如果失敗，印出狀態碼和 GitHub 的說明，
# 然後 SystemExit(1) 讓程式用「失敗」的狀態結束，
# CI 才知道這個 job 失敗
if not resp.ok:
    print(f"建立 issue 失敗：{resp.status_code} {resp.text}")
    raise SystemExit(1)
print(resp.json()["html_url"])