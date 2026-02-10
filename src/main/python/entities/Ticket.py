from entities.AbstractObj import AbstractObj


class Ticket(AbstractObj):

    def __init__(self, json_path):
        super(Ticket, self).__init__(json_path, "Ticket", renaming='ticket', naming_column='subject')

