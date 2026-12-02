from common import get_connection

connection = get_connection()
channel = connection.channel()

channel.queue_declare(queue="hello", durable=True)


def callback(ch, method, properties, body):
    print(f"[✓] Qabul qilindi: {body.decode()}")


channel.basic_consume(
    queue="hello",
    on_message_callback=callback,
    auto_ack=True,
)

print("[*] Xabar kutilmoqda. Chiqish uchun CTRL+C")
channel.start_consuming()