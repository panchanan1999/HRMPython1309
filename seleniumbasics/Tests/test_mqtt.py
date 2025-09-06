import pytest
import time
import paho.mqtt.client as mqtt

# Public broker (HiveMQ)
BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "pytest/embedded/device1"
MESSAGE = "hello-mqtt"

received_messages = []

# MQTT callback
def on_message(client, userdata, msg):
    print(f"Received: {msg.payload.decode()} on topic {msg.topic}")
    received_messages.append(msg.payload.decode())

# Fixture to setup/teardown MQTT client
@pytest.fixture(scope="module")
def mqtt_client():
    client = mqtt.Client()
    client.on_message = on_message
    client.connect(BROKER, PORT, 60)
    client.loop_start()
    yield client
    client.loop_stop()
    client.disconnect()

# Test: Publish & Subscribe
@pytest.mark.cloud
def test_publish_and_subscribe(mqtt_client):
    mqtt_client.subscribe(TOPIC)

    # Clear any old messages
    received_messages.clear()

    # Wait a bit longer to ensure subscription is established
    time.sleep(2)

    mqtt_client.publish(TOPIC, MESSAGE)

    # Wait until message is received (retry loop instead of fixed sleep)
    timeout = time.time() + 5
    while MESSAGE not in received_messages and time.time() < timeout:
        time.sleep(0.2)

    assert MESSAGE in received_messages


# Test: Multiple Messages
@pytest.mark.cloud
def test_multiple_messages(mqtt_client):
    mqtt_client.subscribe(TOPIC)
    time.sleep(1)

    messages_to_send = ["one", "two", "three"]
    for msg in messages_to_send:
        mqtt_client.publish(TOPIC, msg)
        time.sleep(1)

    for msg in messages_to_send:
        assert msg in received_messages
