from langchain.tools import tool
from railway_client import railway_get


@tool
def get_live__train_status(train_number: str) -> dict:
    """
    Get the live status of a train using the RailRadar API.

    Args:
        train_number (str): The train number for which to retrieve the live status.

    Returns:
        dict: A dictionary containing the live status information of the train.
    """
    endpoint = f"/v1/trains/{train_number}/live"

    
    return railway_get(endpoint)





railway_tools = [get_live__train_status]
