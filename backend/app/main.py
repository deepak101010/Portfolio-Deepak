from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, EmailStr
from typing import List, Optional
import json
import os
from datetime import datetime
import uvicorn

# Initialize FastAPI app
app = FastAPI(
    title="Deepak Keshri Portfolio API",
    description="Backend API for Deepak Keshri's Portfolio Website",
    version="1.0.0"
)

# CORS middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class ContactMessage(BaseModel):
    name: str
    email: EmailStr
    message: str
    phone: Optional[str] = None

class ContactResponse(BaseModel):
    success: bool
    message: str
    timestamp: str

class StoredMessage(BaseModel):
    id: str
    name: str
    email: str
    message: str
    phone: Optional[str] = None
    timestamp: str

# Configuration
MESSAGES_FILE = "../messages.json"

# Helper functions
def get_messages_file_path():
    """Get the absolute path to the messages.json file"""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(current_dir, MESSAGES_FILE)

def load_messages() -> List[dict]:
    """Load messages from JSON file"""
    file_path = get_messages_file_path()
    try:
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as file:
                return json.load(file)
        else:
            # Create file if it doesn't exist
            save_messages([])
            return []
    except (json.JSONDecodeError, IOError) as e:
        print(f"Error loading messages: {e}")
        return []

def save_messages(messages: List[dict]):
    """Save messages to JSON file"""
    file_path = get_messages_file_path()
    try:
        # Ensure directory exists
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        with open(file_path, 'w', encoding='utf-8') as file:
            json.dump(messages, file, indent=2, ensure_ascii=False)
    except IOError as e:
        print(f"Error saving messages: {e}")
        raise HTTPException(status_code=500, detail="Failed to save message")

def generate_message_id() -> str:
    """Generate a unique message ID"""
    import uuid
    return str(uuid.uuid4())

# API Routes
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Deepak Keshri's Portfolio API",
        "version": "1.0.0",
        "endpoints": [
            "/contact - POST: Submit contact form",
            "/messages - GET: Retrieve all messages",
            "/messages/{message_id} - GET: Retrieve specific message",
            "/health - GET: Health check"
        ]
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }

@app.post("/contact", response_model=ContactResponse)
async def submit_contact_form(contact_data: ContactMessage):
    """Submit contact form data"""
    try:
        # Load existing messages
        messages = load_messages()
        
        # Create new message with timestamp and ID
        new_message = {
            "id": generate_message_id(),
            "name": contact_data.name,
            "email": contact_data.email,
            "message": contact_data.message,
            "phone": contact_data.phone,
            "timestamp": datetime.now().isoformat()
        }
        
        # Add to messages list
        messages.append(new_message)
        
        # Save updated messages
        save_messages(messages)
        
        return ContactResponse(
            success=True,
            message="Thank you for your message! I'll get back to you soon.",
            timestamp=new_message["timestamp"]
        )
        
    except Exception as e:
        print(f"Error processing contact form: {e}")
        raise HTTPException(
            status_code=500,
            detail="Failed to process contact form. Please try again later."
        )

@app.get("/messages", response_model=List[StoredMessage])
async def get_all_messages():
    """Retrieve all contact messages"""
    try:
        messages = load_messages()
        return [StoredMessage(**msg) for msg in messages]
    except Exception as e:
        print(f"Error retrieving messages: {e}")
        raise HTTPException(
            status_code=500,
            detail="Failed to retrieve messages"
        )

@app.get("/messages/{message_id}", response_model=StoredMessage)
async def get_message_by_id(message_id: str):
    """Retrieve a specific message by ID"""
    try:
        messages = load_messages()
        for message in messages:
            if message.get("id") == message_id:
                return StoredMessage(**message)
        
        raise HTTPException(
            status_code=404,
            detail=f"Message with ID {message_id} not found"
        )
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error retrieving message: {e}")
        raise HTTPException(
            status_code=500,
            detail="Failed to retrieve message"
        )

@app.delete("/messages/{message_id}")
async def delete_message(message_id: str):
    """Delete a specific message by ID"""
    try:
        messages = load_messages()
        original_length = len(messages)
        
        # Filter out the message with the specified ID
        messages = [msg for msg in messages if msg.get("id") != message_id]
        
        if len(messages) == original_length:
            raise HTTPException(
                status_code=404,
                detail=f"Message with ID {message_id} not found"
            )
        
        save_messages(messages)
        
        return {
            "success": True,
            "message": f"Message {message_id} deleted successfully",
            "timestamp": datetime.now().isoformat()
        }
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error deleting message: {e}")
        raise HTTPException(
            status_code=500,
            detail="Failed to delete message"
        )

# Exception handler
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "message": exc.detail,
            "timestamp": datetime.now().isoformat()
        }
    )

# Development server
if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
        log_level="info"
    )