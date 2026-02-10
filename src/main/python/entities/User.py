from entities.AbstractObj import AbstractObj


class User(AbstractObj):

    def __init__(self, json_path):
        super(User, self).__init__(json_path, "User", renaming='user')

