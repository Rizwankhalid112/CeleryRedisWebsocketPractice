import json
from channels.generic.websocket import AsyncWebsocketConsumer


class TaskConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.group_name = 'task_updates'
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        a = data.get('a', 0)
        b = data.get('b', 0)

        from tasks_app.tasks import add_numbers
        add_numbers.delay(a, b)

        await self.send(text_data=json.dumps({
            'status': 'pending',
            'message': f'Adding {a} + {b}... please wait (≈5 seconds)',
        }))

    async def task_result(self, event):
        await self.send(text_data=json.dumps(event['data']))
