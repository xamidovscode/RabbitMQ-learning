import sys
import pika
from common import get_connection

connection = get_connection()
channel = connection.channel()

channel.queue_declare(queue="task_queue", durable=True)

# Terminaldan berilgan matnni olamiz, berilmasa "Oddiy ish..."
message = " ".join(sys.argv[1:]) or "Oddiy ish..."

channel.basic_publish(
    exchange="",
    routing_key="task_queue",
    body=message,
    properties=pika.BasicProperties(
        delivery_mode=pika.DeliveryMode.Persistent,  # xabar diskka yoziladi
    ),
)
print(f"[x] Yuborildi: {message}")

connection.close()