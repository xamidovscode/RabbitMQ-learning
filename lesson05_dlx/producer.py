import json
import sys
import pika
from common import get_connection
from lesson05_dlx.topology import declare_topology, MAIN_EXCHANGE, ROUTING_KEY

# ok     — muvaffaqiyatli bajariladigan vazifa
# fail   — biznes xato beradigan vazifa
# broken — buzilgan JSON
action = sys.argv[1] if len(sys.argv) > 1 else "ok"

connection = get_connection()
channel = connection.channel()
declare_topology(channel)

if action == "broken":
    body = "bu json emas {{{"
else:
    body = json.dumps({"action": action})

channel.basic_publish(
    exchange=MAIN_EXCHANGE,
    routing_key=ROUTING_KEY,
    body=body,
    properties=pika.BasicProperties(
        delivery_mode=pika.DeliveryMode.Persistent,
        content_type="application/json",
    ),
)
print(f"[x] Yuborildi: {body}")

connection.close()