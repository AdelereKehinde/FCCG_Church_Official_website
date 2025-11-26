from fastapi import FastAPI, Depends, HTTPException, status, UploadFile, File, Form, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from typing import List, Optional
import os
import shutil
from datetime import datetime, timedelta
import stripe
from jose import JWTError, jwt
from passlib.context import CryptContext
from dotenv import load_dotenv
from database import get_db, engine, Base
import models
import schemas
from models import ContactMessage
from schemas import ContactMessageBase



load_dotenv()

# Create tables
Base.metadata.create_all(bind=engine)

# FastAPI app
app = FastAPI(title="Fear of God Gospel Church API", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static files
os.makedirs("static/uploads", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Security - USING ENV VARIABLES
SECRET_KEY = os.getenv("SECRET_KEY", "fallback-secret-key-change-this")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 43200  # 30 days

# Admin credentials from environment
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "Ademola")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin1234")
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "adelerekehinde01@gmail.com")

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

# Stripe configuration - USING ENV VARIABLES
stripe.api_key = os.getenv("STRIPE_SECRET_KEY", "sk_test_your_stripe_secret_key")
STRIPE_WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET", "whsec_your_webhook_secret")

# Initialize Admin User
def create_admin_user(db: Session):
    admin_user = db.query(models.User).filter(models.User.email == ADMIN_EMAIL).first()
    if not admin_user:
        hashed_password = pwd_context.hash(ADMIN_PASSWORD)
        admin_user = models.User(
            email=ADMIN_EMAIL,
            hashed_password=hashed_password,
            full_name="Pastor Ademola Adelere",
            role="admin",
            phone="08082133527"
        )
        db.add(admin_user)
        db.commit()
        print("Admin user created successfully!")

# Authentication utilities
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    user = db.query(models.User).filter(models.User.email == email).first()
    if user is None:
        raise credentials_exception
    return user

async def get_current_active_user(current_user: models.User = Depends(get_current_user)):
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user

# Check if user is admin
async def get_admin_user(current_user: models.User = Depends(get_current_active_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    return current_user

# Auth Routes
@app.post("/api/auth/signup", response_model=schemas.UserResponse)
def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):
    try:
        # Check if user already exists
        db_user = db.query(models.User).filter(models.User.email == user.email).first()
        if db_user:
            raise HTTPException(status_code=400, detail="Email already registered")
        
        # Validate password length (bcrypt limit)
        if len(user.password) > 72:
            raise HTTPException(status_code=400, detail="Password too long")
        
        # Hash password and create user
        hashed_password = get_password_hash(user.password)
        db_user = models.User(
            email=user.email,
            hashed_password=hashed_password,
            full_name=user.full_name,
            role=user.role,
            phone=user.phone,
            department=user.department
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Signup failed: {str(e)}")
    
@app.post("/api/auth/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # Check for admin login using email and password
    if form_data.username == ADMIN_EMAIL and form_data.password == ADMIN_PASSWORD:
        # Get or create admin user
        admin_user = db.query(models.User).filter(models.User.email == ADMIN_EMAIL).first()
        if not admin_user:
            # Create admin user if doesn't exist
            hashed_password = get_password_hash(ADMIN_PASSWORD)
            admin_user = models.User(
                email=ADMIN_EMAIL,
                hashed_password=hashed_password,
                full_name="Pastor Ademola Adelere",
                role="admin",
                phone="08082133527",
                department="Leadership"  # ✅ Set department for admin
            )
            db.add(admin_user)
            db.commit()
            db.refresh(admin_user)
    else:
        # Regular user login
        user = db.query(models.User).filter(models.User.email == form_data.username).first()
        if not user or not verify_password(form_data.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        admin_user = user

    # Create access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": admin_user.email}, expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": admin_user
    }

# Admin Dashboard Routes
@app.get("/api/admin/stats")
def get_admin_stats(db: Session = Depends(get_db), admin: models.User = Depends(get_admin_user)):
    total_users = db.query(models.User).count()
    total_payments = db.query(models.Payment).count()
    total_sermons = db.query(models.Sermon).count()
    total_events = db.query(models.Event).count()
    
    # Calculate total donations
    payments = db.query(models.Payment).filter(models.Payment.status == 'succeeded').all()
    total_donations = sum(payment.amount for payment in payments)
    
    # Payment breakdown by type
    payment_breakdown = {}
    for payment_type in ['Tithe', 'Offering', 'Welfare', 'Church Project']:
        type_payments = db.query(models.Payment).filter(
            models.Payment.payment_type == payment_type,
            models.Payment.status == 'succeeded'
        ).all()
        payment_breakdown[payment_type] = sum(p.amount for p in type_payments)
    
    return {
        "total_users": total_users,
        "total_payments": total_payments,
        "total_sermons": total_sermons,
        "total_events": total_events,
        "total_donations": total_donations,
        "payment_breakdown": payment_breakdown
    }

@app.get("/api/admin/users")
def get_all_users(db: Session = Depends(get_db), admin: models.User = Depends(get_admin_user)):
    users = db.query(models.User).all()
    return users

@app.get("/api/admin/payments")
def get_all_payments(db: Session = Depends(get_db), admin: models.User = Depends(get_admin_user)):
    payments = db.query(models.Payment).all()
    return payments

@app.post("/api/admin/announcements")
def create_announcement(announcement: schemas.AnnouncementCreate, db: Session = Depends(get_db), admin: models.User = Depends(get_admin_user)):
    db_announcement = models.Announcement(**announcement.dict())
    db.add(db_announcement)
    db.commit()
    db.refresh(db_announcement)
    return db_announcement

# Sermon Routes
@app.get("/api/sermons", response_model=List[schemas.SermonResponse])
def get_sermons(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    sermons = db.query(models.Sermon).filter(models.Sermon.is_published == True).offset(skip).limit(limit).all()
    return sermons

@app.get("/api/sermons/{sermon_id}", response_model=schemas.SermonResponse)
def get_sermon(sermon_id: int, db: Session = Depends(get_db)):
    sermon = db.query(models.Sermon).filter(models.Sermon.id == sermon_id).first()
    if sermon is None:
        raise HTTPException(status_code=404, detail="Sermon not found")
    return sermon

@app.post("/api/sermons", response_model=schemas.SermonResponse)
def create_sermon(sermon: schemas.SermonCreate, db: Session = Depends(get_db), admin: models.User = Depends(get_admin_user)):
    db_sermon = models.Sermon(**sermon.dict())
    db.add(db_sermon)
    db.commit()
    db.refresh(db_sermon)
    return db_sermon

@app.put("/api/sermons/{sermon_id}")
def update_sermon(sermon_id: int, sermon: schemas.SermonCreate, db: Session = Depends(get_db), admin: models.User = Depends(get_admin_user)):
    db_sermon = db.query(models.Sermon).filter(models.Sermon.id == sermon_id).first()
    if not db_sermon:
        raise HTTPException(status_code=404, detail="Sermon not found")
    
    for key, value in sermon.dict().items():
        setattr(db_sermon, key, value)
    
    db.commit()
    return db_sermon

@app.delete("/api/sermons/{sermon_id}")
def delete_sermon(sermon_id: int, db: Session = Depends(get_db), admin: models.User = Depends(get_admin_user)):
    sermon = db.query(models.Sermon).filter(models.Sermon.id == sermon_id).first()
    if not sermon:
        raise HTTPException(status_code=404, detail="Sermon not found")
    
    db.delete(sermon)
    db.commit()
    return {"message": "Sermon deleted successfully"}

# Event Routes
@app.get("/api/events", response_model=List[schemas.EventResponse])
def get_events(skip: int = 0, limit: int = 100, featured: bool = False, db: Session = Depends(get_db)):
    query = db.query(models.Event)
    if featured:
        query = query.filter(models.Event.is_featured == True)
    events = query.offset(skip).limit(limit).all()
    return events

@app.get("/api/events/{event_id}", response_model=schemas.EventResponse)
def get_event(event_id: int, db: Session = Depends(get_db)):
    event = db.query(models.Event).filter(models.Event.id == event_id).first()
    if event is None:
        raise HTTPException(status_code=404, detail="Event not found")
    return event

@app.post("/api/events", response_model=schemas.EventResponse)
def create_event(event: schemas.EventCreate, db: Session = Depends(get_db), admin: models.User = Depends(get_admin_user)):
    db_event = models.Event(**event.dict())
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event

@app.put("/api/events/{event_id}")
def update_event(event_id: int, event: schemas.EventCreate, db: Session = Depends(get_db), admin: models.User = Depends(get_admin_user)):
    db_event = db.query(models.Event).filter(models.Event.id == event_id).first()
    if not db_event:
        raise HTTPException(status_code=404, detail="Event not found")
    
    for key, value in event.dict().items():
        setattr(db_event, key, value)
    
    db.commit()
    return db_event

@app.delete("/api/events/{event_id}")
def delete_event(event_id: int, db: Session = Depends(get_db), admin: models.User = Depends(get_admin_user)):
    event = db.query(models.Event).filter(models.Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    
    db.delete(event)
    db.commit()
    return {"message": "Event deleted successfully"}

# Ministry Routes
@app.get("/api/ministries", response_model=List[schemas.MinistryResponse])
def get_ministries(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    ministries = db.query(models.Ministry).offset(skip).limit(limit).all()
    return ministries

@app.get("/api/ministries/{ministry_id}", response_model=schemas.MinistryResponse)
def get_ministry(ministry_id: int, db: Session = Depends(get_db)):
    ministry = db.query(models.Ministry).filter(models.Ministry.id == ministry_id).first()
    if ministry is None:
        raise HTTPException(status_code=404, detail="Ministry not found")
    return ministry

@app.post("/api/ministries", response_model=schemas.MinistryResponse)
def create_ministry(ministry: schemas.MinistryCreate, db: Session = Depends(get_db), admin: models.User = Depends(get_admin_user)):
    db_ministry = models.Ministry(**ministry.dict())
    db.add(db_ministry)
    db.commit()
    db.refresh(db_ministry)
    return db_ministry

# Payment Routes
@app.post("/api/create-payment-intent", response_model=schemas.PaymentIntentResponse)
def create_payment_intent(payment_data: schemas.PaymentIntentCreate, current_user: models.User = Depends(get_current_active_user)):
    try:
        intent = stripe.PaymentIntent.create(
            amount=payment_data.amount,
            currency=payment_data.currency,
            metadata={
                "user_id": current_user.id,
                "payment_type": payment_data.payment_type,
                "project_id": payment_data.project_id
            }
        )
        return {"client_secret": intent.client_secret}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/api/payments", response_model=schemas.PaymentResponse)
def create_payment(payment: schemas.PaymentCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_active_user)):
    db_payment = models.Payment(
        user_id=current_user.id,
        **payment.dict(),
        status="succeeded"
    )
    db.add(db_payment)
    db.commit()
    db.refresh(db_payment)
    return db_payment

@app.get("/api/payments/user", response_model=List[schemas.PaymentResponse])
def get_user_payments(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_active_user)):
    payments = db.query(models.Payment).filter(models.Payment.user_id == current_user.id).all()
    return payments

# Church Projects Routes
@app.get("/api/projects", response_model=List[schemas.ProjectResponse])
def get_projects(db: Session = Depends(get_db)):
    projects = db.query(models.Project).filter(models.Project.is_active == True).all()
    return projects

@app.post("/api/projects", response_model=schemas.ProjectResponse)
def create_project(project: schemas.ProjectCreate, db: Session = Depends(get_db), admin: models.User = Depends(get_admin_user)):
    db_project = models.Project(**project.dict())
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

# Blog Routes
@app.get("/api/blog", response_model=List[schemas.BlogPostResponse])
def get_blog_posts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    posts = db.query(models.BlogPost).offset(skip).limit(limit).all()
    return posts

@app.get("/api/blog/{slug}", response_model=schemas.BlogPostResponse)
def get_blog_post(slug: str, db: Session = Depends(get_db)):
    post = db.query(models.BlogPost).filter(models.BlogPost.slug == slug).first()
    if post is None:
        raise HTTPException(status_code=404, detail="Blog post not found")
    return post

# Gallery Routes
@app.get("/api/gallery", response_model=List[schemas.GalleryResponse])
def get_gallery_images(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    images = db.query(models.Gallery).offset(skip).limit(limit).all()
    return images

@app.post("/api/gallery", response_model=schemas.GalleryResponse)
def create_gallery_image(gallery: schemas.GalleryCreate, db: Session = Depends(get_db), admin: models.User = Depends(get_admin_user)):
    db_gallery = models.Gallery(**gallery.dict())
    db.add(db_gallery)
    db.commit()
    db.refresh(db_gallery)
    return db_gallery

# Contact Routes
@app.post("/api/contact", response_model=schemas.ContactResponse)
def create_contact_submission(contact: schemas.ContactCreate, db: Session = Depends(get_db)):
    db_contact = models.ContactSubmission(**contact.dict())
    db.add(db_contact)
    db.commit()
    db.refresh(db_contact)
    return db_contact

# File Upload
@app.post("/api/upload")
async def upload_file(file: UploadFile = File(...)):
    try:
        # Create unique filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{timestamp}_{file.filename}"
        file_location = f"static/uploads/{filename}"
        
        with open(file_location, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        return {"filename": filename, "url": f"/static/uploads/{filename}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Stripe Webhook
@app.post("/api/webhook")
async def stripe_webhook(request: Request, db: Session = Depends(get_db)):
    payload = await request.body()
    sig_header = request.headers.get('stripe-signature')
    
    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, STRIPE_WEBHOOK_SECRET
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail="Invalid payload")
    except stripe.error.SignatureVerificationError as e:
        raise HTTPException(status_code=400, detail="Invalid signature")
    
    # Handle the event
    if event['type'] == 'payment_intent.succeeded':
        payment_intent = event['data']['object']
        print(f"Payment succeeded: {payment_intent['id']}")
        
        # Update payment status in database
        payment = db.query(models.Payment).filter(
            models.Payment.stripe_payment_intent_id == payment_intent['id']
        ).first()
        
        if payment:
            payment.status = 'succeeded'
            db.commit()
    
    return {"status": "success"}

@app.post("/api/newsletter/subscribe")
async def subscribe_newsletter(subscriber: dict):
    email = subscriber.get("email")
    
    # Validate email
    if not email or "@" not in email:
        return JSONResponse(
            status_code=400,
            content={"message": "Please provide a valid email address"}
        )
    
    try:
        return {"message": "Successfully subscribed to newsletter!"}
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"message": "Subscription failed. Please try again."}
        )
    
@app.get("/api/prayer-requests")
def get_prayer_requests(db: Session = Depends(get_db)):
    prayers = db.query(models.PrayerRequest).all()
    return prayers

@app.post("/api/prayer-requests")
def create_prayer_request(prayer: schemas.PrayerRequestCreate, db: Session = Depends(get_db)):
    db_prayer = models.PrayerRequest(**prayer.dict())
    db.add(db_prayer)
    db.commit()
    db.refresh(db_prayer)
    return db_prayer

@app.patch("/api/prayer-requests/{prayer_id}")
def update_prayer_request(prayer_id: int, prayer_update: dict, db: Session = Depends(get_db)):
    prayer = db.query(models.PrayerRequest).filter(models.PrayerRequest.id == prayer_id).first()
    if not prayer:
        raise HTTPException(status_code=404, detail="Prayer request not found")
    
    for key, value in prayer_update.items():
        setattr(prayer, key, value)
    
    db.commit()
    return prayer

# Contact messages endpoint
@app.get("/api/admin/contacts")
def get_contact_messages(db: Session = Depends(get_db), admin: models.User = Depends(get_admin_user)):
    messages = db.query(models.ContactSubmission).all()
    return messages

@app.patch("/api/admin/contacts/{message_id}/read")
def mark_message_as_read(message_id: int, db: Session = Depends(get_db), admin: models.User = Depends(get_admin_user)):
    message = db.query(models.ContactSubmission).filter(models.ContactSubmission.id == message_id).first()
    if not message:
        raise HTTPException(status_code=404, detail="Message not found")
    
    message.is_read = True
    db.commit()
    return message

@app.post("/api/create-bank-transfer-intent", response_model=schemas.BankTransferIntentResponse)
def create_bank_transfer_intent(
    payment_data: schemas.BankTransferIntentCreate, 
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    try:
        # Create a PaymentIntent with bank transfer as payment method
        intent = stripe.PaymentIntent.create(
            amount=payment_data.amount,  # amount in kobo
            currency='ngn',
            payment_method_types=['card', 'bank_transfer'],
            metadata={
                "user_id": current_user.id,
                "payment_type": payment_data.payment_type,
                "project_id": payment_data.project_id,
                "bank_name": payment_data.bank_name,
                "account_number": payment_data.account_number
            },
            description=payment_data.description or f"{payment_data.payment_type} - Church Donation"
        )
        
        # Create payment record in database
        db_payment = models.Payment(
            user_id=current_user.id,
            amount=payment_data.amount / 100,  # Convert back to Naira
            currency='NGN',
            payment_type=payment_data.payment_type,
            stripe_payment_intent_id=intent.id,
            status='pending',
            bank_name=payment_data.bank_name,
            account_number=payment_data.account_number,
            description=payment_data.description
        )
        db.add(db_payment)
        db.commit()
        db.refresh(db_payment)
        
        return {
            "client_secret": intent.client_secret,
            "payment_intent_id": intent.id,
            "amount": intent.amount,
            "currency": intent.currency,
            "payment_id": db_payment.id
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Bank transfer intent creation failed: {str(e)}")


# Create payment intent with Nigerian bank transfer - FIXED
@app.post("/api/create-bank-transfer-intent", response_model=schemas.BankTransferIntentResponse)
def create_bank_transfer_intent(
    payment_data: schemas.BankTransferIntentCreate, 
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    try:
        # Create a PaymentIntent with bank transfer as payment method
        intent = stripe.PaymentIntent.create(
            amount=payment_data.amount,  # amount in kobo
            currency='ngn',
            payment_method_types=['card', 'bank_transfer'],
            metadata={
                "user_id": current_user.id,
                "payment_type": payment_data.payment_type,
                "project_id": payment_data.project_id,
                "bank_name": payment_data.bank_name,
                "account_number": payment_data.account_number
            },
            description=payment_data.description or f"{payment_data.payment_type} - Church Donation"
        )
        
        # Create payment record in database
        db_payment = models.Payment(
            user_id=current_user.id,
            amount=payment_data.amount / 100,  # Convert back to Naira
            currency='NGN',
            payment_type=payment_data.payment_type,
            stripe_payment_intent_id=intent.id,
            status='pending',
            bank_name=payment_data.bank_name,
            account_number=payment_data.account_number,
            description=payment_data.description
        )
        db.add(db_payment)
        db.commit()
        db.refresh(db_payment)
        
        return {
            "client_secret": intent.client_secret,
            "payment_intent_id": intent.id,
            "amount": intent.amount,
            "currency": intent.currency,
            "payment_id": db_payment.id
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Bank transfer intent creation failed: {str(e)}")


def generate_ussd_code(amount: int, payment_intent_id: str) -> str:
    """Generate a mock USSD code for demonstration"""
    # This is a simplified version - in production, integrate with actual USSD service
    amount_in_naira = amount / 100
    short_id = payment_intent_id[-8:].upper()
    return f"*723*{amount_in_naira}*{short_id}#"

@app.post("/api/confirm-bank-transfer")
def confirm_bank_transfer(confirmation_data: dict, db: Session = Depends(get_db)):
    try:
        payment_intent_id = confirmation_data.get('payment_intent_id')
        if not payment_intent_id:
            raise HTTPException(status_code=400, detail="Payment intent ID is required")
        
        payment_intent = stripe.PaymentIntent.retrieve(payment_intent_id)
        
        if payment_intent.status == 'succeeded':
            # Update payment status in database
            payment = db.query(models.Payment).filter(
                models.Payment.stripe_payment_intent_id == payment_intent_id
            ).first()
            
            if payment:
                payment.status = 'succeeded'
                db.commit()
            
            return {
                "status": "succeeded", 
                "message": "Payment confirmed successfully",
                "payment_intent": payment_intent
            }
        else:
            return {
                "status": payment_intent.status, 
                "message": "Payment not yet confirmed",
                "payment_intent": payment_intent
            }
            
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Confirmation failed: {str(e)}")

@app.get("/api/payments/{payment_id}/status", response_model=schemas.PaymentStatusResponse)
def get_payment_status(payment_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_active_user)):
    try:
        payment = db.query(models.Payment).filter(
            models.Payment.id == payment_id,
            models.Payment.user_id == current_user.id
        ).first()
        
        if not payment:
            raise HTTPException(status_code=404, detail="Payment not found")
        
        # If we have a Stripe payment intent ID, check its status
        if payment.stripe_payment_intent_id:
            try:
                payment_intent = stripe.PaymentIntent.retrieve(payment.stripe_payment_intent_id)
                # Update local status if different
                if payment.status != payment_intent.status:
                    payment.status = payment_intent.status
                    db.commit()
                    db.refresh(payment)  # Refresh to get updated data
            except Exception as e:
                print(f"Error retrieving payment intent: {e}")
                # Don't raise exception, just continue with current status
        
        return {
            "payment_id": payment.id,
            "status": payment.status,
            "amount": payment.amount,
            "currency": payment.currency,
            "payment_type": payment.payment_type,
            "created_at": payment.created_at
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/api/stripe/nigerian-banks")
def get_nigerian_banks():
    try:
        banks = [
            {"id": "uba", "name": "United Bank for Africa (UBA)", "code": "033"},
            {"id": "gtb", "name": "Guaranty Trust Bank (GTB)", "code": "058"},
            {"id": "firstbank", "name": "First Bank of Nigeria", "code": "011"},
            {"id": "zenith", "name": "Zenith Bank", "code": "057"},
            {"id": "access", "name": "Access Bank", "code": "044"},
            {"id": "fidelity", "name": "Fidelity Bank", "code": "070"},
            {"id": "union", "name": "Union Bank", "code": "032"},
            {"id": "polaris", "name": "Polaris Bank", "code": "076"},
            {"id": "opay", "name": "Opay", "code": "999"},
            {"id": "palmpay", "name": "PalmPay", "code": "999"},
            {"id": "moniepoint", "name": "Moniepoint", "code": "999"},
            {"id": "kuda", "name": "Kuda Bank", "code": "999"}
        ]
        return banks
    except Exception as e:
        # Log the actual error for debugging
        print(f"Error in get_nigerian_banks: {e}")
        raise HTTPException(
            status_code=500, 
            detail="Unable to fetch bank list at the moment"
        )

# ---------------------- CONTACT ENDPOINTS ----------------------

@app.post("/contact/send")
def send_contact_message(data: ContactMessageBase, db: Session = Depends(get_db)):
    new_msg = ContactMessage(
        name=data.name,
        phone=data.phone,
        email=data.email,
        subject=data.subject,
        message=data.message,
        status="unread",
        created_at=datetime.utcnow()
    )
    db.add(new_msg)
    db.commit()
    db.refresh(new_msg)
    return {"message": "Message sent successfully", "data": new_msg}


@app.get("/contact/all")
def get_all_contact_messages(db: Session = Depends(get_db)):
    return db.query(ContactMessage).order_by(ContactMessage.created_at.desc()).all()


@app.put("/contact/read/{message_id}")
def mark_message_as_read(message_id: int, db: Session = Depends(get_db)):
    message = db.query(ContactMessage).filter(ContactMessage.id == message_id).first()
    if not message:
        raise HTTPException(status_code=404, detail="Message not found")
    message.status = "read"
    db.commit()
    return {"message": "Message marked as read"}

@app.delete("/contact/{message_id}")
def delete_contact_message(message_id: int, db: Session = Depends(get_db)):
    message = db.query(ContactMessage).filter(ContactMessage.id == message_id).first()
    if not message:
        raise HTTPException(status_code=404, detail="Message not found")
    
    db.delete(message)
    db.commit()
    return {"message": f"Message with ID {message_id} deleted successfully"}
    
# Initialize admin user on startup
@app.on_event("startup")
def startup_event():
    db = next(get_db())
    create_admin_user(db)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)