import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
channel.queue_declare(queue='hello')

def callback(ch, method, properties, body):
    print(f" [x] Reçu : {body.decode()}")

channel.basic_consume(queue='hello', on_message_callback=callback, auto_ack=True)
print(' [*] En attente de messages. CTRL+C pour quitter.')
channel.start_consuming()
