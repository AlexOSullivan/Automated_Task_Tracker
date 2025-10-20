import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

OWNER = "AlexOSullivan"
REPO = "Automated_Task_Tracker"

BASE_URL = f"https://api.github.com/repos/{OWNER}/{REPO}/issues"

HEADERS = {
    "Authorization": f"token {GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3+json"
}


def print_issue(issue):
    """Print only key details of a GitHub issue."""
    print("--------------------------------------------------")
    print(f"Issue Number : #{issue['number']}")
    print(f"Title        : {issue['title']}")
    print(f"State        : {issue['state']}")
    print(f"URL          : {issue['html_url']}")
    print(f"Created At   : {issue.get('created_at', 'N/A')}")
    print(f"Closed At    : {issue.get('closed_at', 'N/A')}")
    print("--------------------------------------------------\n")


def create_issue(title, body=""):
    """Create a new GitHub issue and print readable details."""
    data = {"title": title, "body": body}
    response = requests.post(BASE_URL, json=data, headers=HEADERS)

    if response.status_code == 201:
        issue = response.json()
        print("Issue created successfully.")
        print_issue(issue)
    else:
        print(f"Failed to create issue: {response.status_code}")
        return None


def list_issues(state="open"):
    """List GitHub issues in a readable format."""
    response = requests.get(f"{BASE_URL}?state={state}", headers=HEADERS)
    if response.status_code == 200:
        issues = response.json()
        if not issues:
            print(f"No {state} issues found.")
        else:
            for issue in issues:
                print_issue(issue)
        return issues
    else:
        print(f"Failed to fetch issues: {response.status_code}")
        return None


def close_issue(issue_number):
    """Close a GitHub issue and print readable details."""
    url = f"{BASE_URL}/{issue_number}"
    data = {"state": "closed"}
    response = requests.patch(url, json=data, headers=HEADERS)

    if response.status_code == 200:
        issue = response.json()
        print(f"Issue #{issue_number} closed successfully.")
        print_issue(issue)
        return issue
    else:
        print(f"Failed to close issue: {response.status_code}")
        return None