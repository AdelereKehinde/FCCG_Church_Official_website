from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# User Schemas
class UserBase(BaseModel):
    email: str
    full_name: str
    phone: str
    department: str = "Not assigned"
    role: str = "member"

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    is_active: bool
    date_joined: datetime
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse

# Sermon Schemas
class SermonBase(BaseModel):
    title: str
    preacher: str
    scripture_passage: Optional[str] = None
    sermon_date: datetime
    video_url: Optional[str] = None
    audio_file_url: Optional[str] = None
    sermon_summary: Optional[str] = None
    thumbnail_url: Optional[str] = None
    is_published: bool = False

class SermonCreate(SermonBase):
    pass

class SermonResponse(SermonBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Event Schemas
class EventBase(BaseModel):
    title: str
    description: Optional[str] = None
    start_date: datetime
    end_date: Optional[datetime] = None
    venue: Optional[str] = None
    image_url: Optional[str] = None
    is_featured: bool = False

class EventCreate(EventBase):
    pass

class EventResponse(EventBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Payment Schemas
class PaymentBase(BaseModel):
    amount: float
    currency: str = "NGN"  # Changed to NGN
    payment_type: str

class PaymentCreate(PaymentBase):
    pass

class PaymentResponse(PaymentBase):
    id: int
    user_id: int
    stripe_payment_intent_id: Optional[str] = None
    status: str
    created_at: datetime
    
    # New fields for Nigerian banking
    bank_name: Optional[str] = None
    bank_code: Optional[str] = None
    account_number: Optional[str] = None
    reference: Optional[str] = None
    description: Optional[str] = None
    
    class Config:
        from_attributes = True

# Stripe Payment Intent
class PaymentIntentCreate(BaseModel):
    amount: int
    currency: str = "ngn"
    payment_type: str
    project_id: Optional[int] = None

class PaymentIntentResponse(BaseModel):
    client_secret: str

# Nigerian Bank Transfer Schemas - ADD THESE
class BankTransferIntentCreate(BaseModel):
    amount: int
    payment_type: str
    project_id: Optional[int] = None
    bank_name: Optional[str] = None
    account_number: Optional[str] = None
    description: Optional[str] = None

class BankTransferIntentResponse(BaseModel):
    client_secret: str
    payment_intent_id: str
    amount: int
    currency: str
    payment_id: int

# USSD Payment Schemas - ADD THESE
class USSDPaymentCreate(BaseModel):
    amount: int
    payment_type: str
    bank: Optional[str] = None

class USSDPaymentResponse(BaseModel):
    client_secret: str
    payment_intent_id: str
    ussd_code: str
    payment_id: int

# Payment Status Schema - ADD THIS
class PaymentStatusResponse(BaseModel):
    payment_id: int
    status: str
    amount: float
    currency: str
    payment_type: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Blog Post Schemas
class BlogPostBase(BaseModel):
    title: str
    content: str
    featured_image: Optional[str] = None
    slug: str

class BlogPostCreate(BlogPostBase):
    pass

class BlogPostResponse(BlogPostBase):
    id: int
    author_id: int
    published_date: datetime
    updated_date: Optional[datetime] = None
    
    class Config:
        from_attributes = True

# Ministry Schemas
class MinistryBase(BaseModel):
    name: str
    description: Optional[str] = None
    leader: Optional[str] = None
    contact_email: Optional[str] = None
    meeting_times: Optional[str] = None
    image_url: Optional[str] = None

class MinistryCreate(MinistryBase):
    pass

class MinistryResponse(MinistryBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Gallery Schemas
class GalleryBase(BaseModel):
    image_url: str
    caption: Optional[str] = None
    event_id: Optional[int] = None

class GalleryCreate(GalleryBase):
    pass

class GalleryResponse(GalleryBase):
    id: int
    uploaded_at: datetime
    
    class Config:
        from_attributes = True

# Contact Schemas
class ContactBase(BaseModel):
    name: str
    email: str
    subject: str
    message: str

class ContactCreate(ContactBase):
    pass

class ContactResponse(ContactBase):
    id: int
    submitted_at: datetime
    is_read: bool
    
    class Config:
        from_attributes = True

# Announcement Schemas
class AnnouncementBase(BaseModel):
    title: str
    content: str
    is_active: bool = True

class AnnouncementCreate(AnnouncementBase):
    pass

class AnnouncementResponse(AnnouncementBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Project Schemas
class ProjectBase(BaseModel):
    name: str
    description: str
    target_amount: float
    current_amount: float = 0
    deadline: Optional[datetime] = None
    is_active: bool = True

class ProjectCreate(ProjectBase):
    pass

class ProjectResponse(ProjectBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class PrayerRequestBase(BaseModel):
    title: str
    description: str
    contact_info: Optional[dict] = None
    prayer_focus: Optional[str] = None
    is_urgent: bool = False
    is_anonymous: bool = False

class PrayerRequestCreate(PrayerRequestBase):
    pass

class PrayerRequestResponse(PrayerRequestBase):
    id: int
    status: str
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

class PrayerNoteBase(BaseModel):
    content: str

class PrayerNoteCreate(PrayerNoteBase):
    pass

class PrayerNoteResponse(PrayerNoteBase):
    id: int
    prayer_request_id: int
    created_at: datetime

class ContactMessageBase(BaseModel):
    name: str
    phone: str | None = None
    email: str
    subject: str
    message: str

class ContactMessageResponse(ContactMessageBase):
    id: int
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True