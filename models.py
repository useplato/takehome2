from typing import List, Literal, Optional, Any
from pydantic import BaseModel

class MutationDiff(BaseModel):
	old: Any
	new: Any

class Mutation(BaseModel):
	table_name: str # name of the database table modified
	action: Literal["INSERT", "DELETE", "UPDATE"]
	data: dict # the final value of the modified
	primary_key_value: dict # all the primary keys and their corrsponding values
	diffs: Optional[dict[str, MutationDiff]] # for UPDATE actions, shows the old and new values for that column

class Session(BaseModel):
	correct: bool
	mutations: List[Mutation] # Ordered list of database mutations
