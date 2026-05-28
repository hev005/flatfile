from flat_file_db import FlatFileDB


db = FlatFileDB()


db.create_user(
    person_id=1,
    first_name="Heval",
    last_name="Tirpan",
    address="Testvej",
    street_number="12",
    password="hemmeligt123",
    enabled=True
)

print("Bruger oprettet")


user = db.get_user(1)

print("Dekrypteret bruger:")
print(user)


login_ok = db.verify_login(1, "hemmeligt123")

print("Login med korrekt password:")
print(login_ok)


wrong_login = db.verify_login(1, "forkertpassword")

print("Login med forkert password:")
print(wrong_login)


db.update_user(
    person_id=1,
    first_name="Heval",
    last_name="Tirpan",
    address="Nyvej",
    street_number="99",
    enabled=True
)

updated_user = db.get_user(1)

print("Opdateret bruger:")
print(updated_user)


db.disable_user(1)

disabled_login = db.verify_login(1, "hemmeligt123")

print("Login efter bruger er disabled:")
print(disabled_login)