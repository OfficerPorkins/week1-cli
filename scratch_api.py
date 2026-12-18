import requests

response = requests.get("https://api.github.com/users/OfficerPorkins") 
print(response.status_code)
data = response.json()
print(type(data))
print(data["login"])
print(data.keys())
print(data["public_repos"])
print(data["repos_url"])

repos_response = requests.get(data["repos_url"])
repos = repos_response.json()
print(type(repos))
print(len(repos))
print(repos[0]["name"])

def get_repo_names(username):
    response = requests.get(f"https://api.github.com/users/{username}")
    if response.status_code != 200:
        return None
    data = response.json()
    repos_response = requests.get(data["repos_url"])
    if repos_response.status_code != 200:
        return None
    repos = repos_response.json()
    return [repo["name"] for repo in repos]

def main():
    print(get_repo_names("OfficerPorkins"))
    print(get_repo_names("this-user-definitely-does-not-exist-98765"))

if __name__ == "__main__":
    main()