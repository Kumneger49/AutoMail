# we will have a router node that decides what to do with the email we just received

# import the dependencies 

from langgraph.graph import MessagesState, StateGraph
from typing import TypedDict, Literal
from typing_extensions import Annotated
# define the schema 

class state(MessagesState):
    email:str
    classification:Literal["ignore", "respond", "notify"]

