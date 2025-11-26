from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, Float, ForeignKey,JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    phone = Column(String(20))
    department = Column(String(100), default="Not assigned")  # ✅ Added default
    role = Column(String(50), default="member")
    is_active = Column(Boolean, default=True)
    date_joined = Column(DateTime(timezone=True), server_default=func.now())
    
    payments = relationship("Payment", back_populates="user")
    blog_posts = relationship("BlogPost", back_populates="author")

class Sermon(Base):
    __tablename__ = "sermons"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    preacher = Column(String(255), nullable=False)
    scripture_passage = Column(String(255))
    sermon_date = Column(DateTime(timezone=True), nullable=False)
    video_url = Column(String)
    audio_file_url = Column(String)
    sermon_summary = Column(Text)
    thumbnail_url = Column(String(500))
    is_published = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Event(Base):
    __tablename__ = "events"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    start_date = Column(DateTime(timezone=True), nullable=False)
    end_date = Column(DateTime(timezone=True))
    venue = Column(String(255))
    image_url = Column(String)
    is_featured = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    gallery_images = relationship("Gallery", back_populates="event")

class Payment(Base):
    __tablename__ = "payments"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    amount = Column(Float, nullable=False)
    currency = Column(String(3), default="NGN")  # Changed to NGN
    payment_type = Column(String(100), nullable=False)
    stripe_payment_intent_id = Column(String(255))
    status = Column(String(50), default="pending")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # New fields for Nigerian banking
    bank_name = Column(String(255))
    bank_code = Column(String(10))
    account_number = Column(String(20))
    reference = Column(String(100))
    description = Column(Text)
    
    user = relationship("User", back_populates="payments")

class BlogPost(Base):
    __tablename__ = "blog_posts"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    author_id = Column(Integer, ForeignKey("users.id"))
    published_date = Column(DateTime(timezone=True), server_default=func.now())
    updated_date = Column(DateTime(timezone=True), onupdate=func.now())
    featured_image = Column(String)
    slug = Column(String(255), unique=True, index=True)
    
    author = relationship("User", back_populates="blog_posts")

class Ministry(Base):
    __tablename__ = "ministries"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    leader = Column(String(255))
    contact_email = Column(String(255))
    meeting_times = Column(Text)
    image_url = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Gallery(Base):
    __tablename__ = "gallery"
    
    id = Column(Integer, primary_key=True, index=True)
    event_id = Column(Integer, ForeignKey("events.id"), nullable=True)
    image_url = Column(String(500), nullable=False)
    caption = Column(String(500))
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())
    
    event = relationship("Event", back_populates="gallery_images")

class ContactSubmission(Base):
    __tablename__ = "contact_submissions"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False)
    subject = Column(String(255), nullable=False)
    message = Column(Text, nullable=False)
    submitted_at = Column(DateTime(timezone=True), server_default=func.now())
    is_read = Column(Boolean, default=False)

class Announcement(Base):
    __tablename__ = "announcements"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Project(Base):
    __tablename__ = "projects"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    target_amount = Column(Float, nullable=False)
    current_amount = Column(Float, default=0)
    deadline = Column(DateTime(timezone=True))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class PrayerRequest(Base):
    __tablename__ = "prayer_requests"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    contact_info = Column(JSON)  # Store as JSON: {name, email, phone}
    prayer_focus = Column(String(255))
    status = Column(String(50), default="pending")  # pending, in_progress, answered
    is_urgent = Column(Boolean, default=False)
    is_anonymous = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class PrayerNote(Base):
    __tablename__ = "prayer_notes"
    
    id = Column(Integer, primary_key=True, index=True)
    prayer_request_id = Column(Integer, ForeignKey("prayer_requests.id"))
    content = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    prayer_request = relationship("PrayerRequest")    

class ContactMessage(Base):
    __tablename__ = "contact_messages"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(120), nullable=False)
    phone = Column(String(50), nullable=True)
    email = Column(String(120), nullable=False)
    subject = Column(String(120), nullable=False)
    message = Column(Text, nullable=False)
    status = Column(String(20), default="unread")   # unread/read
    created_at = Column(DateTime, default=datetime.utcnow)

    