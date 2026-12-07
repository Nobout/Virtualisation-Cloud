import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
channel.queue_declare(queue='hello')

channel.basic_publish(exchange='', routing_key='hello', body='Salut depuis Docker !')
print(" [x] Message envoyé : 'Salut depuis Docker !'")
connection.close()
