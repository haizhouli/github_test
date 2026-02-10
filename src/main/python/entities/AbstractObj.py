from abc import ABC, abstractmethod
from utils.Logger import get_logger
import json
import os
import pandas as pd
from functools import reduce

LOGGER = get_logger()


class AbstractObj(ABC):
    """
    Abstract object for organization, ticket and user
    Implementing basic functions.
    """

    @abstractmethod
    def __init__(self, json_path, dataset_name, join_id='organization_id', renaming='default_name', is_org=False,
                 naming_column='name'):

        self.__json_path = json_path
        self.__df = self.__generate_pandas_df()
        self.__join_id = join_id
        self.__renaming = renaming
        self.__two_column_df = None
        self.__is_org = is_org
        self.__naming_column = naming_column
        self.__dataset_name = dataset_name

    def __generate_pandas_df(self):
        """
        Generate pandas dataframe from .json file
        :return:
        """

        if not bool(self.__json_path):
            LOGGER.error("Please provide valid json path.")
            return None
        if not os.path.exists(self.__json_path):
            LOGGER.error("Path can't be found. Please provide valid json path.")
            return None

        with open(file=self.__json_path) as f:
            json_dict = json.load(f)

            if not bool(json_dict):
                LOGGER.error("The content of {0} is wrong, please check your json format.".format(self.__json_path))
                f.close()
                return None
            else:
                df = pd.DataFrame.from_dict(json_dict, orient='columns')

            f.close()

            return df

    def get_pandas_df(self):
        return self.__df

    def get_join_id(self):
        return self.__join_id

    def get_renaming(self):
        return self.__renaming

    def get_dataset_name(self):
        """
        :return: "Organization", "User", "Ticket"
        """
        return self.__dataset_name

    def __table_consolidation_for_merge(self, join_id, df, renaming):
        """
        Consolidate dataframe for merge
        :param join_id: normally 'organization_id', for organization, '_id'
        :param df: original dataframe from json file
        :param name_after: ie ticket_name
        :param is_org: if organization object, relates to if needs to consolidate 'name' column to an array
        :param naming_column: default 'name'
        :return: a 2-column df ['organization_id', <column name sent by name_after>]
        """

        if df.empty:
            LOGGER.error("Please input correct dataframe.")
            return
        # select needed columns
        df_output = df[[join_id, self.__naming_column]]
        # if not orgnization df, then consolidate column 'name'
        if not self.__is_org:
            df_output = df_output.groupby(join_id)[self.__naming_column].apply(list).reset_index()
        # make sure join_id is int
        df_output[join_id].astype(int)
        # change column names, ie. user['organization_id', 'name'] to ticket['organization_id', 'user_name']
        df_output.columns = ['organization_id', renaming]

        return df_output

    def merge_three_tables(self, df_1, df_2):
        """
        Merge 3 tables by organization_id. Input tables are 2-column tables from other 2 datasets.
        :param df_1:
        :param df_2:
        :return:
        """

        df_self = self.get_pandas_df()
        if df_self is None or df_1 is None or df_2 is None or \
                df_self.empty or df_1.empty or df_2.empty:
            LOGGER.error("Input data frame is null for merging purpose. Please check input.")
            return

        dfs = [df_self, df_1, df_2]

        if self.__is_org:

            df_final = reduce(lambda left, right: pd.merge(left, right, left_on='_id',
                                                           right_on='organization_id').drop('organization_id', axis=1)
                              , dfs)
        else:
            df_final = reduce(lambda left, right: pd.merge(left, right,
                                                           on='organization_id')
                              , dfs)

        return df_final

    def get_two_columns_df(self):
        """
        Get a df with 2 columns for merging purpose
        :return:
        """
        if self.__two_column_df is None or self.__two_column_df.empty:
            df_self = self.get_pandas_df()
            if df_self is None or df_self.empty:
                LOGGER.error("Input organization data frame is null. Please check input.")
                return None
            self.__two_column_df = self.__table_consolidation_for_merge(self.get_join_id(), df_self,
                                                                        self.get_renaming())

        return self.__two_column_df

    def if_contains_column(self, column_name):
        """
        Check if column of df contains given input string
        :param column_name:
        :return:
        """
        if self.__df is not None or not self.__df.empty:
            if column_name in self.__df.columns:
                return True

        return False

    def query(self, merged_df, column_name, value):
        """
        Query column by value
        :param merged_df:
        :param column_name:
        :param value:
        :return:
        """
        if merged_df is None or merged_df.empty:
            LOGGER.error("Merged dataframe is empty !")
            return None

        if type(value) is not int and value.isdigit():
            value = int(value)

        result_df = merged_df[merged_df[column_name] == value]

        return result_df





