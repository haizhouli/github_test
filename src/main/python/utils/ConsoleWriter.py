from utils.Logger import get_logger

LOGGER = get_logger()


class ConsoleWriter:
    """
    1. Generate merged dataframes
    2. Receive users' inputs
    3. Output search results by user inputs
    """

    def __init__(self, org, user, ticket):
        self.__org = org
        self.__user = user
        self.__ticket = ticket

        # Init merged columns
        self.__df_org_merged = None
        self.__df_user_merged = None
        self.__df_ticket_merged = None
        self.__init_merged_df()

    def run(self):
        """
        Runnable function for console writer
        :return:
        """

        console_input = self.__welcome()

        # Check if merged df is None or empty
        if self.__df_org_merged is None or self.__df_org_merged.empty or \
                self.__df_user_merged is None or self.__df_user_merged.empty or \
                self.__df_ticket_merged is None or self.__df_ticket_merged.empty:
            LOGGER.error("Can't generate valid merged dataframes. Please check input ！")
            return

        while console_input != "quit":

            console_input = input("\t\tSelect search option:\n"
                                  "\t\t* Press 1 to search Zendesk\n"
                                  "\t\t* Press 2 to view a list of searchable fields\n"
                                  "\t\t* Type 'quit' to exit\n")

            self.__quit_app(console_input)
            if console_input is "1":
                self.__search_variables()
            elif console_input is "2":
                self.__show_list_of_searchable_fields()
            else:
                console_input = input("Invalid input, please try to type 1, 2 or 'quit'\n")
                self.__quit_app(console_input)
                continue

    def __search_variables(self):
        """
        Search term and value by user's input
        :return:
        """
        console_input = input("Select 1) User or 2) Tickets or 3) Organization 4) Cancel \n")
        self.__quit_app(console_input)
        entity = None
        merged_df = None
        while console_input != "quit":
            if console_input is "1":
                entity = self.__user
                merged_df = self.__df_user_merged
                break
            elif console_input is "2":
                entity = self.__ticket
                merged_df = self.__df_ticket_merged
                break
            elif console_input is "3":
                entity = self.__org
                merged_df = self.__df_org_merged
                break
            elif console_input is "4":
                print("Cancel ! \n")
                return
            else:
                console_input = input("Invalid input, please try to type 1, 2, 3, 4 or 'quit'\n")
                self.__quit_app(console_input)
                continue
        search_term = input("Enter search term \n")
        self.__quit_app(search_term)
        # Check availability of search term
        while search_term != "quit" and search_term != "cancel":
            if entity.if_contains_column(search_term):
                break
            else:
                print("Invalid search term.")
                search_term = input("Please enter valid search term or enter 'quit' to quit, enter 'cancel'"
                                    "to cancel \n")
                self.__quit_app(search_term)
                continue
        if search_term == "cancel":
            print("Cancel!\n")
            return

        search_value = input("Enter search value \n")
        self.__quit_app(search_value)
        # Check availability of search value and return search results.
        while search_value != "quit" and search_value != "cancel":
            search_df = entity.query(merged_df, search_term, search_value)
            if search_df is None or search_df.empty:
                print("Search {0} for {1} with value {2}. \n".format(entity.get_dataset_name(),
                                                                     search_term, search_value))
                print("No results found")
                search_value = input("Enter search value or enter 'quit' to quit or enter 'cancel' to cancel\n")
                self.__quit_app(console_input)
                continue
            else:
                self.__print_df_rows(search_df, entity.get_dataset_name())
                break
        if search_value == "cancel":
            print("Cancel!\n")
            return

    def __show_list_of_searchable_fields(self):
        """
        Print lists of searchable fields for all three datasets
        :return:
        """
        self.__print_df_columns(self.__org)
        self.__print_df_columns(self.__user)
        self.__print_df_columns(self.__ticket)

    def __welcome(self):
        """
        Welcome terms.
        :return:
        """
        print("Welcome to zendesk search !\n")
        console_input = input("Type 'quit' to exit at any time. Press 'Enter' to continue. \n")
        self.__quit_app(console_input)
        return console_input

    def __quit_app(self, console_input):
        """
        Quit app if capture 'quit'
        :param console_input:
        :return:
        """
        if console_input == "quit":
            print("Application quit ! Bye")
            exit()

    def __init_merged_df(self):
        """
        Init merged df, merge one original df with 2 other 2-columns dfs.
        :return:
        """
        if self.__org is None or self.__user is None or self.__ticket is None:
            LOGGER.error("Null org, user or ticket!")
            return

        df_org_2c = self.__org.get_two_columns_df()
        df_user_2c = self.__user.get_two_columns_df()
        df_ticket_2c = self.__ticket.get_two_columns_df()

        if df_org_2c is None or df_user_2c is None or df_ticket_2c is None or \
                df_org_2c.empty or df_user_2c.empty or df_ticket_2c.empty:
            LOGGER.error("Wrongly generate empty or None 2 columns dataframe !")

        self.__df_org_merged = self.__org.merge_three_tables(df_user_2c, df_ticket_2c)

        self.__df_user_merged = self.__user.merge_three_tables(df_org_2c, df_ticket_2c)

        self.__df_ticket_merged = self.__ticket.merge_three_tables(df_org_2c, df_user_2c)

    def __print_df_columns(self, obj):
        """
        Print df columns
        :param obj:
        :return:
        """
        if obj is None:
            LOGGER.error("Can't print the columns of empty object !")
            return
        print("Search {0} with\n".format(obj.get_dataset_name()))
        self.__print_column_names(obj.get_pandas_df())

    def __print_df_rows(self, df, dataset_name):
        """
        Print rows horizontally, if two
        :param df:
        :return:
        """
        if df is None or df.empty:
            LOGGER.error("Can't print the columns of empty object !")
            return
        df = df.fillna(0)
        column_lists = df.columns
        length = len(column_lists)
        for index_row, row in df.iterrows():
            for index, column in enumerate(column_lists):
                if index == length - 1 or (index == length - 2 and dataset_name == "Organization"):
                    for i, item in enumerate(row[index]):
                        print("{0}_{1:<15}{2}\n".format(column, i, item))
                else:
                    if type(row[index]) is float:
                        row[index] = int(row[index])
                    print("{0:<20}{1}\n".format(column, row[index]))

    def __print_column_names(self, df):
        """
        Print column names to console
        :param df:
        :return:
        """
        if df is None or df.empty:
            LOGGER.error("Can't print the columns of empty object !")
            return

        column_lists = df.columns
        for item in column_lists:
            print("{0}\n".format(item))




