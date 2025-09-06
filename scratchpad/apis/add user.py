import requests

# BASE_URL = "https://opensource-demo.orangehrmlive.com"
# LOGIN_URL = f"{BASE_URL}/web/index.php/auth/validate"
# USER_URL = f"{BASE_URL}/web/index.php/api/v2/admin/users"
#
# # ---------- LOGIN ----------
# def login(username="Admin", password="admin123"):
#     payload = {"username": username, "password": password}
#     response = requests.post(LOGIN_URL, json=payload)
#     assert response.status_code == 200, "Login failed!"
#     token = response.json().get("token")
#     return {"Authorization": f"Bearer {token}"}
#
# # ---------- GET USERS ----------
# def test_get_users():
#     headers = login()
#     response = requests.get(USER_URL, headers=headers)
#     assert response.status_code == 200
#     print("Users:", response.json())
#
import requests

BASE_URL = "https://opensource-demo.orangehrmlive.com"
USERS_URL = f"{BASE_URL}/web/index.php/api/v2/admin/users"

headers = {
    "Accept": "application/json",
    "Content-Type": "application/json",
    "Cookie": "orangehrm=31vpn08o3jojprqt5ldnj0atsv",  # tumhara session cookie
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36",
    "Referer": "https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index"
}

response = requests.get(USERS_URL, headers=headers)

print("Status:", response.status_code)
print("Response:", response.text[:500])  # first 500 chars only


# ---------- ADD USER ----------
# def test_add_user():
#     headers = login()
#     payload = {
#         "username": "testuser123",
#         "password": "Test@1234",
#         "status": True,
#         "employeeId": 1,
#         "userRoleId": 2
#     }
#     response = requests.post(USER_URL, json=payload, headers=headers)
#     assert response.status_code in [200, 201, 409]  # 409 if user already exists
#     print("Add User Response:", response.json())

# ---------- GET USER BY ID ----------
# def test_get_user_by_id(user_id=1):
#     headers = login()
#     response = requests.get(f"{USER_URL}/{user_id}", headers=headers)
#     assert response.status_code == 200
#     print("User Details:", response.json())

# ---------- DELETE USER ----------
# def test_delete_user(user_id=1):
#     headers = login()
#     response = requests.delete(f"{USER_URL}/{user_id}", headers=headers)
#     assert response.status_code in [200, 404]
#     print("Delete User Response:", response.json())
