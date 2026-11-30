import requests

def main() -> None:
    print("Hello from python-week1!")
    r = requests.get("https://api.github.com")
    print("GitHub API status:", r.status_code)

if __name__ == "__main__":
    main()
