import time
from common import get_connection

connection = get_connection()
channel = connection.channel()

channel.queue_declare(queue="task_queue", durable=True)


def callback(ch, method, properties, body):
    message = body.decode()
    print(f"[>] Boshlandi: {message}")
    time.sleep(message.count("."))   # har bir nuqta = 1 soniya ish
    print(f"[✓] Tugadi: {message}")


channel.basic_consume(
    queue="task_queue",
    on_message_callback=callback,
    auto_ack=True,
)

print("[*] Worker ishga tushdi. Chiqish uchun CTRL+C")
channel.start_consuming()
