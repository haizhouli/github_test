import pytest
import os
from entities.Organization import Organization
from entities.Ticket import Ticket
from entities.User import User
from utils.ConsoleWriter import ConsoleWriter

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

def __get_org_user_and_ticket():
    config_org = ROOT_DIR + "/organizations.json"

    config_user = ROOT_DIR + "/users.json"

    config_ticket = ROOT_DIR + "/tickets.json"

    org = Organization(config_org)

    ticket = Ticket(config_ticket)

    user = User(config_user)

    return org, user, ticket

org, user, ticket = __get_org_user_and_ticket()

def test_input():

    df = org.get_pandas_df()

    assert df.iloc[0]['_id'] == 101

def test_two_column_df():

    df_org_2c = org.get_two_columns_df()
    df_user_2c = user.get_two_columns_df()
    df_ticket_2c = ticket.get_two_columns_df()

    assert bool(set(df_org_2c.columns).intersection(['organization_id', 'organization']))
    assert bool(set(df_user_2c.columns).intersection(['organization_id', 'user']))
    assert bool(set(df_ticket_2c.columns).intersection(['organization_id', 'ticket']))

def test_merged_df():
    df_org_2c = org.get_two_columns_df()
    df_user_2c = user.get_two_columns_df()
    df_ticket_2c = ticket.get_two_columns_df()

    df_org_merged = org.merge_three_tables(df_user_2c, df_ticket_2c)

    df_user_merged = user.merge_three_tables(df_org_2c, df_ticket_2c)

    df_ticket_merged = ticket.merge_three_tables(df_org_2c, df_user_2c)

    assert bool(set([item for item in df_org_merged.columns if item not in
                    org.get_pandas_df()]).intersection(['user_name', 'subject']))
    assert bool(set([item for item in df_user_merged.columns if item not in
                    user.get_pandas_df()]).intersection(['organization_name', 'subject']))
    assert bool(set([item for item in df_ticket_merged.columns if item not in
                    ticket.get_pandas_df()]).intersection(['organization_name', 'user_name']))

def test_query():

    writer = ConsoleWriter(org, user, ticket)

    df_org_2c = org.get_two_columns_df()
    df_user_2c = user.get_two_columns_df()
    df_ticket_2c = ticket.get_two_columns_df()

    df_org_merged = org.merge_three_tables(df_user_2c, df_ticket_2c)
    df_user_merged = user.merge_three_tables(df_org_2c, df_ticket_2c)
    df_ticket_merged = ticket.merge_three_tables(df_org_2c, df_user_2c)

    df = org.query(df_org_merged, '_id', '101')

    #writer._ConsoleWriter__print_df_rows(df, org.get_dataset_name())

    assert len(df.index) == 1

    df_2 = user.query(df_user_merged, 'name', "Francisca Rasmussen")
    #writer._ConsoleWriter__print_df_rows(df_2, user.get_dataset_name())

    assert len(df_2.index) == 1

    df_3 = ticket.query(df_ticket_merged, 'type', 'incident')
    #writer._ConsoleWriter__print_df_rows(df_3, ticket.get_dataset_name())

    assert len(df_3.index) == 33
