import json
import sys
from common import get_connection

if len(sys.argv) < 3:
    print("Ishlatish: python -m lesson04_topic.subscriber <servis> <binding_key> [binding_key ...]")
    sys.exit(1)

service = sys.argv[1]
binding_keys = sys.argv[2:]
queue_name = f"lesson4_{service}"

connection = get_connection()
channel = connection.channel()

channel.exchange_declare(
    exchange="domain_events",
    exchange_type="topic",
    durable=True,
)
channel.queue_declare(queue=queue_name, durable=True)

# Har bir binding key uchun alohida bog'lanish
for key in binding_keys:
    channel.queue_bind(exchange="domain_events", queue=queue_name, routing_key=key)
    print(f"[+] {queue_name} ← '{key}'")

channel.basic_qos(prefetch_count=1)


def callback(ch, method, properties, body):
    event = json.loads(body)
    print(f"[{service}] {method.routing_key} → {event['data']}")
    ch.basic_ack(delivery_tag=method.delivery_tag)


channel.basic_consume(queue=queue_name, on_message_callback=callback)

print(f"[*] '{service}' tinglamoqda. CTRL+C — chiqish")
channel.start_consuming()