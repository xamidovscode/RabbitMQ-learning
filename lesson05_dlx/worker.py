import json
import time
from common import get_connection
from lesson05_dlx.topology import declare_topology, MAIN_QUEUE

# Xatoda xabarni qayta navbatga qo'yamizmi? (tajriba uchun)
REQUEUE_ON_ERROR = True


def process(task):
    """Haqiqiy biznes logika shu yerda bo'ladi."""
    if task["action"] == "fail":
        raise ValueError("Biznes xato: vazifani bajarib bo'lmadi")
    time.sleep(1)


def callback(ch, method, properties, body):
    try:
        task = json.loads(body)
        print(f"[>] Qayta ishlanmoqda: {task}")
        process(task)
        ch.basic_ack(delivery_tag=method.delivery_tag)
        print("[✓] Tayyor")
    except Exception as e:
        print(f"[✗] Xato: {e}")
        # Xabarni rad etamiz
        ch.basic_nack(delivery_tag=method.delivery_tag, requeue=REQUEUE_ON_ERROR)


connection = get_connection()
channel = connection.channel()
declare_topology(channel)
channel.basic_qos(prefetch_count=1)
channel.basic_consume(queue=MAIN_QUEUE, on_message_callback=callback)

print(f"[*] Worker ishga tushdi (requeue={REQUEUE_ON_ERROR}). CTRL+C — chiqish")
channel.start_consuming()