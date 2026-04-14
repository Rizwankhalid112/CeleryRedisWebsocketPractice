import time
from celery import shared_task
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer


@shared_task
def add_numbers(a, b):
    """Simulate a heavy computation by sleeping, then return the sum."""
    time.sleep(5)
    result = a + b

    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        'task_updates',
        {
            'type': 'task_result',
            'data': {
                'status': 'completed',
                'result': result,
                'message': f'{a} + {b} = {result}',
            },
        },
    )
    return result
