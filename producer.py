from kafka import KafkaProducer

producer = KafkaProducer(bootstrap_servers="localhost:9092")

print("Kafka Producer started. Type messages to send to Kafka topic 'test-topic'.")
print("Type 'exit' to quit.\n")

while True:
    message = input(">> ")

    if message.lower() == "exit":
        print("Exiting Kafka producer.")
        break

    producer.send("test-topic", message.encode("utf-8"))
    producer.flush()

producer.close()
