# access_control.py

# List of allowed Telegram user IDs
ALLOWED_USERS = {
    1372748966,   # Your user ID
    # 987654321, # Add more users later
}

def is_authorized(user_id: int) -> bool:
    return user_id in ALLOWED_USERS
