import requests

BASE_URL = "https://opensource-demo.orangehrmlive.com"

session = requests.Session()

login_url = f"{BASE_URL}/web/index.php/auth/validate"
payload = {
    "username": "Admin",
    "password": "admin123"
}

response = session.post(login_url, data=payload)

print("Login status:", response.status_code)
print("Cookies:", session.cookies.get_dict())
