import json
import sys
import pika
from common import get_connection

connection = get_connection()
channel = connection.channel()

# Fanout turidagi exchange yaratamiz
channel.exchange_declare(
    exchange="user_events",
    exchange_type="fanout",
    durable=True,
)

email = sys.argv[1] if len(sys.argv) > 1 else "ali@example.com"

event = {
    "event": "user.created",
    "email": email,
}

channel.basic_publish(
    exchange="user_events",   # endi o'z exchange'imizga yuboramiz
    routing_key="",           # fanout routing key'ga qaramaydi
    body=json.dumps(event),
    properties=pika.BasicProperties(
        delivery_mode=pika.DeliveryMode.Persistent,
        content_type="application/json",
    ),
)
print(f"[x] Event yuborildi: {event}")

connection.close()