MAIN_EXCHANGE = "tasks"
DLX_EXCHANGE = "tasks.dlx"
MAIN_QUEUE = "tasks.main"
DEAD_QUEUE = "tasks.dead"
ROUTING_KEY = "task"


def declare_topology(channel):
    # 1. O'lik xabarlar uchun exchange va queue
    channel.exchange_declare(exchange=DLX_EXCHANGE, exchange_type="fanout", durable=True)
    channel.queue_declare(queue=DEAD_QUEUE, durable=True)
    channel.queue_bind(exchange=DLX_EXCHANGE, queue=DEAD_QUEUE)

    # 2. Asosiy exchange va queue
    channel.exchange_declare(exchange=MAIN_EXCHANGE, exchange_type="direct", durable=True)
    channel.queue_declare(
        queue=MAIN_QUEUE,
        durable=True,
        arguments={
            # Rad etilgan xabarlar shu exchange'ga yuboriladi
            "x-dead-letter-exchange": DLX_EXCHANGE,
        },
    )
    channel.queue_bind(exchange=MAIN_EXCHANGE, queue=MAIN_QUEUE, routing_key=ROUTING_KEY)