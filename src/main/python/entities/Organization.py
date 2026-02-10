from utils.Logger import get_logger
from entities.AbstractObj import AbstractObj

LOGGER = get_logger()


class Organization(AbstractObj):
    """
    Organization objects:
    Inherit from abstract objects.
    Loading organization.json to pandas dataframe.
    Then merge with ticket and user dataframes by organization_id
    """

    def __init__(self, json_path):
        """
        init pandas dataframe
        :param json_path: the path of organization.json, input from argument
        """
        super(Organization, self).__init__(json_path=json_path,
                                           dataset_name="Organization",
                                           join_id='_id',
                                           renaming='organization',
                                           is_org=True)



