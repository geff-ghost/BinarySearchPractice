from userdatabase import UserDatabase

class User:
    def __init__(self, username, name, email):
        self.username = username
        self.name = name
        self.email = email

        # print("User '{}' created".format(self.username))

    def introduce_yourself(self, guest_name):
        print("Hi {}, I'm {}! Contact me at {}".format(guest_name, self.name, self.email))

    def __repr__(self):
        return "User(username= '{}', name= '{}', email= '{}')".format(self.username, self.name, self.email)

    def __str__(self):
        return self.__repr__()

player_one = User('gingles', 'Ahmed', 'ahmed@example.com')
miraa = User('kittycat', 'Miraa', 'miraa@example.com')
john = User('KingPin', 'John', 'john@example.com')
jane = User('Her', 'jane', 'jane@example.com')
mike = User('Yaakuzi', 'mike', 'mike@example.com')
bilal = User('BroCode', 'bilal', 'bilal@example.com')
luck = User('Alfred', 'luck', 'luck@example.com')
charles = User('Teddy', 'charles', 'charles@example.com')
angie = User('SweetG', 'angie', 'angie@example.coma')

users = [player_one, miraa, john, jane, mike, bilal, luck, charles, angie]
database = UserDatabase()

for user in users:
    database.insert(user)

# print(database.list_all())
print(database.find('SweetG'))

print(database.insert(User('JARVIS', 'geoffrey', 'geoffrey@example.com')))
