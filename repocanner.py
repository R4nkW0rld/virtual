import subprocess
import time

Target_org = "test.toeraju.favitech.co.ke"
Repos = ["repo1", "repo2", "repo3"]

def hunt(repo):
    # run trufflehog and capture the output
    url = f"https://github.com/{Target_org}/{repo}"
    cmd = ["trufflehog", "git", url]
    result = subprocess.run(cmd, capture_output=True, text=True)

    # parse the output and print any findings
    if result.stdout.strip():
        print(f"Secrets found in {repo}:")
        print(result.stdout)

        # trigger an alert if secrets are found
        print(f"ALERT: Secrets found in {repo}!")


if __name__ == "__main__":
    while True:
        for repo in Repos:
            hunt(repo)
        time.sleep(3600)  # wait for an hour before scanning again   

