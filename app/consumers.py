import json
from channels.generic.websocket import AsyncWebsocketConsumer

from app.models import Log, EventType


class EchoConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.accept()
        await Log.objects.acreate(event_type=EventType.CONNECT)
        await self.send(text_data=json.dumps({"message": "Connected!"}))

    async def receive(self, text_data):
        data = json.loads(text_data)
        await Log.objects.acreate(event_type=EventType.RECEIVE)
        await self.send(text_data=json.dumps({
            "echo": data.get("message", "")
        }))

    async def disconnect(self, close_code):
        await Log.objects.acreate(event_type=EventType.DISCONNECT)
