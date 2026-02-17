from pydantic import BaseModel, Field
from enum import Enum
from typing import List, Optional



class ItemCreate(BaseModel):
    name: str = ""
    description: str = ""

class IssuePriority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"

class IssueStatus(str, Enum):
    open = "open"
    in_progress = "in_progress"
    done = "done"

class IssueCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=10, max_length=1000)
    priority: IssuePriority = IssuePriority.medium

class IssueUpdate(BaseModel):
    title: Optional[str] = Field(default = None, max_length=100)
    description: Optional[str] = Field(default = None, max_length=1000)
    priority: Optional[IssuePriority] = None
    status: Optional[IssueStatus] = None

class IssueOut(BaseModel):
    id: str
    title: str
    description: str
    priority: IssuePriority
    status: IssueStatus