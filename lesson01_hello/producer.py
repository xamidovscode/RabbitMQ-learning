from common import get_connection

connection = get_connection()
channel = connection.channel()

channel.queue_declare(queue="hello", durable=True)

channel.basic_publish(
    exchange="",
    routing_key="hello",
    body="Salom, RabbitMQ!",
)
print("[x] Xabar yuborildi")

connection.close()