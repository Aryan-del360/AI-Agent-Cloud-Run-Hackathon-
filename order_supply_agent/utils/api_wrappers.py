import time
import random

def notify_warehouse(order_id: str, items: list, customer_address: str, priority_flag: bool):
    """
    Simulates notifying a warehouse of a new order to be packed.
    """
    priority = "URGENT" if priority_flag else "standard"
    print(f"NOTIFYING WAREHOUSE for order {order_id} ({priority} priority):")
    print(f"  Items: {', '.join(items)}")
    print(f"  Address: {customer_address}")
    time.sleep(1)
    print(f"✅ Warehouse acknowledged order {order_id}. Packing in progress.")
    return f"notification_sent_{random.randint(1000, 9999)}"

def generate_shipping_label(order_id: str, destination: str, courier: str) -> dict:
    """
    Simulates generating a shipping label for a packed order.
    """
    print(f"GENERATING shipping label for order {order_id} via {courier.upper()}...")
    time.sleep(1)
    tracking_number = f"{courier[:3].upper()}{random.randint(100000, 999999)}"
    label_info = {
        "order_id": order_id,
        "courier": courier,
        "destination": destination,
        "tracking_number": tracking_number,
        "label_pdf_url": f"https://example.com/labels/{order_id}.pdf"
    }
    print(f"✅ Label generated for {order_id}. Tracking: {tracking_number}")
    return label_info

def schedule_dispatch(order_id: str, courier: str, shipping_preference: str) -> dict:
    """
    Simulates scheduling a pickup with a logistics partner.
    """
    print(f"SCHEDULING dispatch for order {order_id} with {courier.upper()} ({shipping_preference})...")
    time.sleep(1)
    pickup_id = f"pickup_{random.randint(1000, 9999)}"
    confirmation = {
        "order_id": order_id,
        "courier": courier,
        "status": "pickup_scheduled",
        "pickup_id": pickup_id,
        "estimated_pickup_time": "Tomorrow, 10:00 AM"
    }
    print(f"✅ Pickup scheduled for {order_id}. Confirmation ID: {pickup_id}")
    return confirmation
