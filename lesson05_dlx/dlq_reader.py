from common import get_connection
from lesson05_dlx.topology import declare_topology, DEAD_QUEUE


def callback(ch, method, properties, body):
    print(f"[☠] O'lik xabar: {body.decode()}")

    # RabbitMQ o'lik xabarga x-death sarlavhasini qo'shadi
    headers = properties.headers or {}
    for death in headers.get("x-death", []):
        print(f"    sabab:  {death.get('reason')}")
        print(f"    queue:  {death.get('queue')}")
        print(f"    marta:  {death.get('count')}")

    ch.basic_ack(delivery_tag=method.delivery_tag)


connection = get_connection()
channel = connection.channel()
declare_topology(channel)
channel.basic_consume(queue=DEAD_QUEUE, on_message_callback=callback)

print("[*] O'lik xabarlar o'qilmoqda. CTRL+C — chiqish")
channel.start_consuming()