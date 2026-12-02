import json
import sys
import pika
from common import get_connection

if len(sys.argv) < 2:
    print("Ishlatish: python -m lesson04_topic.publisher <routing_key> [matn]")
    sys.exit(1)

routing_key = sys.argv[1]
text = " ".join(sys.argv[2:]) or "test"

connection = get_connection()
channel = connection.channel()

channel.exchange_declare(
    exchange="domain_events",
    exchange_type="topic",
    durable=True,
)

event = {"event": routing_key, "data": text}

channel.basic_publish(
    exchange="domain_events",
    routing_key=routing_key,      # endi routing key muhim!
    body=json.dumps(event),
    properties=pika.BasicProperties(
        delivery_mode=pika.DeliveryMode.Persistent,
        content_type="application/json",
    ),
)
print(f"[x] Yuborildi [{routing_key}]: {text}")

connection.close()