"""
Safe configuration helper.

Set MONGODB_URI in your local environment if/when MongoDB integration
is implemented. Never commit real database credentials to GitHub.
"""

import os

MONGODB_URI = os.getenv("MONGODB_URI", "")

if not MONGODB_URI:
    print("MONGODB_URI is not configured. Using prototype in-memory storage.")
