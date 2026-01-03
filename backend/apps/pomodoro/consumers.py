import json
from channels.generic.websocket import AsyncWebsocketConsumer

class PomodoroConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.user = self.scope['user']
        if self.user.is_anonymous:
            await self.close()
            return
        
        self.room_name = f'pomodoro_{self.user.id}'
        self.room_group_name = f'pomodoro_{self.user.id}'
        
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        
        await self.accept()
    
    async def disconnect(self, close_code):
        if hasattr(self, 'room_group_name'):
            await self.channel_layer.group_discard(
                self.room_group_name,
                self.channel_name
            )
    
    async def receive(self, text_data):
        data = json.loads(text_data)
        message_type = data.get('type')
        
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'pomodoro_message',
                'message': data
            }
        )
    
    async def pomodoro_message(self, event):
        message = event['message']
        
        await self.send(text_data=json.dumps(message))
