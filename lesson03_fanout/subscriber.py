import json
import sys
from common import get_connection

# Servis nomini terminaldan olamiz: email, hr, ...
service = sys.argv[1] if len(sys.argv) > 1 else "email"
queue_name = f"{service}_queue"

connection = get_connection()
channel = connection.channel()

channel.exchange_declare(
    exchange="user_events",
    exchange_type="fanout",
    durable=True,
)

# Har bir servisning o'z queue'si
channel.queue_declare(queue=queue_name, durable=True)

# Binding: "user_events ga kelgan xabarlarni mening queue'imga ham yubor"
channel.queue_bind(exchange="user_events", queue=queue_name)

channel.basic_qos(prefetch_count=1)


def callback(ch, method, properties, body):
    event = json.loads(body)
    print(f"[{service}] Qabul qilindi: {event['event']} → {event['email']}")
    ch.basic_ack(delivery_tag=method.delivery_tag)


channel.basic_consume(queue=queue_name, on_message_callback=callback)

print(f"[*] '{service}' servisi '{queue_name}' ni tinglamoqda. CTRL+C — chiqish")
channel.start_consuming()