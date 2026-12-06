
import threading

devices = {
    "LIGHT": "OFF",
    "FAN": "OFF",
    "DOOR": "LOCKED"
}

device_lock = threading.Lock()


def get_status():
    with device_lock:
        return " | ".join(
            f"{name}: {state}"
            for name, state in devices.items()
        )


def control_device(device, action):
    device = device.upper()
    action = action.upper()

    with device_lock:
        if device not in devices:
            return "ERROR Device not found"

        if device == "DOOR":
            if action == "LOCK":
                devices[device] = "LOCKED"
            elif action == "UNLOCK":
                devices[device] = "UNLOCKED"
            else:
                return "ERROR Door supports LOCK or UNLOCK"

        else:
            if action not in ("ON", "OFF"):
                return "ERROR Device supports ON or OFF"

            devices[device] = action

        return f"OK {device} is now {devices[device]}"
