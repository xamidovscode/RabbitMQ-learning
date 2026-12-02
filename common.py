import pika


def get_connection():
    credentials = pika.PlainCredentials("admin", "admin123")
    params = pika.ConnectionParameters(
        host="localhost",
        port=5673,
        credentials=credentials,
    )
    return pika.BlockingConnection(params)