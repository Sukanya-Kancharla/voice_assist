import sounddevice as sd

print("=" * 80)
print("DEFAULT DEVICE")
print("=" * 80)

print(sd.default.device)

print("\n" + "=" * 80)
print("ALL INPUT DEVICES")
print("=" * 80)

devices = sd.query_devices()

for index, device in enumerate(devices):
    if device["max_input_channels"] > 0:
        print(f"{index} : {device['name']}")