from datetime import datetime
from enum import Enum
from typing import Optional

class DeliveryStatus(Enum):
    SENT = "SENT"
    DELIVERED = "DELIVERED"
    READ = "READ"

class MessageDelivery:
    def __init__(self):
        self.message_id = None
        self.receiver_id = None
        self.status = None
        self.delivered_at: Optional[datetime] = None
        self.read_at: Optional[datetime] = None




