"""
Notification module for sending push notifications
"""
import requests
from config import Config


def send_push_notification(message: str) -> bool:
    """
    Send a push notification using Pushover service
    
    Args:
        message: The message to send
        
    Returns:
        True if successful, False otherwise
    """
    if not Config.PUSHOVER_ENABLED:
        print(f"Pushover disabled. Message: {message}")
        return False
    
    try:
        response = requests.post(
            Config.PUSHOVER_URL,
            data={
                "token": Config.PUSHOVER_TOKEN,
                "user": Config.PUSHOVER_USER,
                "message": message,
            },
            timeout=5
        )
        return response.status_code == 200
    except Exception as e:
        print(f"Error sending push notification: {e}")
        return False
