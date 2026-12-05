from typing import override
from django.db import models
from abc import ABC, abstractmethod
from datetime import datetime

# Create your models here.
class BaseEntity(ABC):
    @abstractmethod
    def validate(self):
        pass

    def to_dict(self):
        return {
            key: value
            for key, value in self.__dict__.items()
        }

class Reporter(BaseEntity):
    def __init__(self, id, name = None, email = None, team = None):
        self.id = id
        self.name = name
        self.email = email
        self.team = team

    def validate(self):
        if not self.name:
            raise ValueError('Name cannot be empty')
        if not self.email or '@' not in self.email:
            raise ValueError('Invalid email')

class Issue(BaseEntity):
    def __init__(self,id, title = None, description = None, status = None, priority = None, reporter_id = None, created_at = None):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.reporter_id = reporter_id
        if not created_at:
            self.created_at = str(datetime.now())
        else:
            self.created_at = created_at

    def validate(self):
        if not self.title:
            raise ValueError('Title cannot be empty')
        if self.status not in ['open','in_progress','resolved','closed']:
            raise ValueError('Status is not one of the defined values')
        if self.priority not in ['low','medium','high','critical']:
            raise ValueError('Priority is not one of the defined values')
    
    def describe(self):
        return f"{self.title} [{self.priority}]"

class CriticalIssue(Issue):
    @override
    def describe(self):
        return f"[URGENT] {self.title} — needs immediate attention"

class LowPriorityIssue(Issue):
    @override
    def describe(self):
        return f"{self.title} — low priority, handle when free"