import json
from crypto_service import encrypt_text, decrypt_text, hash_password, check_password


class FlatFileDB:
    def __init__(self, filename="users.json"):
        self.filename = filename

    def load_users(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                return json.load(file)
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            return []

    def save_users(self, users):
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(users, file, indent=4)

    def create_user(self, person_id, first_name, last_name, address, street_number, password, enabled=True):
        users = self.load_users()

        new_user = {
            "person_id": person_id,
            "first_name": encrypt_text(first_name),
            "last_name": encrypt_text(last_name),
            "address": encrypt_text(address),
            "street_number": encrypt_text(street_number),
            "password": hash_password(password),
            "enabled": enabled
        }

        users.append(new_user)
        self.save_users(users)

    def get_user(self, person_id):
        users = self.load_users()

        for user in users:
            if user["person_id"] == person_id:
                return {
                    "person_id": user["person_id"],
                    "first_name": decrypt_text(user["first_name"]),
                    "last_name": decrypt_text(user["last_name"]),
                    "address": decrypt_text(user["address"]),
                    "street_number": decrypt_text(user["street_number"]),
                    "password": user["password"],
                    "enabled": user["enabled"]
                }

        return None

    def update_user(self, person_id, first_name, last_name, address, street_number, enabled):
        users = self.load_users()

        for user in users:
            if user["person_id"] == person_id:
                user["first_name"] = encrypt_text(first_name)
                user["last_name"] = encrypt_text(last_name)
                user["address"] = encrypt_text(address)
                user["street_number"] = encrypt_text(street_number)
                user["enabled"] = enabled
                self.save_users(users)
                return True

        return False

    def delete_user(self, person_id):
        users = self.load_users()

        new_users = []
        for user in users:
            if user["person_id"] != person_id:
                new_users.append(user)

        self.save_users(new_users)

    def disable_user(self, person_id):
        users = self.load_users()

        for user in users:
            if user["person_id"] == person_id:
                user["enabled"] = False
                self.save_users(users)
                return True

        return False

    def verify_login(self, person_id, password):
        users = self.load_users()

        for user in users:
            if user["person_id"] == person_id:
                if user["enabled"] is False:
                    return False

                return check_password(password, user["password"])

        return False