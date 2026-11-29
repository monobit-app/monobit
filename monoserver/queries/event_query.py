import strawberry
from strawberry.types import Info
from graphql import GraphQLError
from typing import List

from monoserver.permissions import IsAuthenticated
from monoserver.types import EventType


@strawberry.type
class EventQuery:
    @strawberry.field(permission_classes=[IsAuthenticated])
    def recent_events(self, info: Info) -> List[EventType]:
        pass
