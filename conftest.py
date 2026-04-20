import sys
import os

# Add server/ to sys.path so bare imports like "from app import app" resolve
# correctly when pytest runs from the project root.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "server"))