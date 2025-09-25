from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "test-topic",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    enable_auto_commit=True
)

for message in consumer:      
    print(f"Received: {message.value.decode()}")

consumer.close()
