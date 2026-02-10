import argparse
from utils.Logger import get_logger
from entities.Organization import Organization
from entities.Ticket import Ticket
from entities.User import User
from utils.ConsoleWriter import ConsoleWriter
import os

LOGGER = get_logger()

if __name__ == '__main__':
    ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

    LOGGER.debug("The path of project is {0}".format(ROOT_DIR))
    # Argument Parser
    parser = argparse.ArgumentParser(description='Bakery eval')
    parser.add_argument('-o', '--organization', default="/properties/organizations.json",
                        help='Input file organizations.json path')
    parser.add_argument('-u', '--user', default="/properties/users.json", help='Input file user.json path')
    parser.add_argument('-t', '--ticket', default="/properties/tickets.json", help='Input file ticket.json path')

    args = parser.parse_args()

    org_path = ROOT_DIR+args.organization
    user_path = ROOT_DIR+args.user
    ticket_path = ROOT_DIR+args.ticket

    obj_org = Organization(org_path)
    obj_user = User(user_path)
    obj_ticket = Ticket(ticket_path)

    writer = ConsoleWriter(obj_org, obj_user, obj_ticket)

    writer.run()

