import strawberry
import strawberry_django
from enum import Enum
from datetime import datetime
from strawberry.scalars import JSON

from monoserver.models import User, Message, Channel, UserAvatar, MessageAttachment

import strawberry


@strawberry.enum
class ChannelVisibilityEnum(str, Enum):
    PUBLIC = "public"
    PRIVATE = "private"
    OPEN = "open"
    DIRECT = "direct"


@strawberry.type
class BaseFileType:
    id: str
    key: str
    filename: str | None
    content_type: str | None
    size: int
    storage: str


@strawberry_django.type(UserAvatar)
class UserAvatarType(BaseFileType):
    pass


@strawberry_django.type(MessageAttachment)
class MessageAttachmentType(BaseFileType):
    pass


@strawberry_django.type(User)
class UserType:
    id: str
    username: str
    email_address: str
    full_name: str
    display_name: str
    identity_type: str
    is_admin: bool
    
    @strawberry_django.field
    def avatar(self) -> UserAvatarType | None:
        return self.avatar


@strawberry.type
class AccountStatusType:
    is_logged_in: bool
    logged_in_user: UserType | None


@strawberry_django.type(Channel)
class ChannelType:
    id: str
    owner: UserType
    owner_id: str
    name: str
    visibility: ChannelVisibilityEnum
    created_at: datetime


@strawberry_django.type(Message)
class MessageType:
    channel_id: str
    channel: ChannelType
    id: str
    sender: UserType
    content: str
    parent_id: str
    created_at: datetime
    attachments: list[MessageAttachmentType]


@strawberry.type
class EventType:
    id: str
    type: str
    data: JSON
