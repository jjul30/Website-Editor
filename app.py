import os
import logging
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from werkzeug.middleware.proxy_fix import ProxyFix

# Set up logging
logging.basicConfig(level=logging.DEBUG)

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)

# create the app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# configure the database, using SQLite as fallback if PostgreSQL fails
database_url = os.environ.get("DATABASE_URL", "sqlite:///school_site.db")
# If the DATABASE_URL points to a disabled Neon database, use SQLite instead
if "neon.tech" in database_url and "ep-round-sunset-afvwvkjj" in database_url:
    database_url = "sqlite:///school_site.db"
    
app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_recycle": 300,
    "pool_pre_ping": True,
}

# configure file uploads
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'static/uploads'

# initialize the app with the extension
db.init_app(app)

with app.app_context():
    # Make sure to import the models here or their tables won't be created
    import models  # noqa: F401
    
    # Import routes after models
    import routes  # noqa: F401

    db.create_all()
    
    # Create default admin user and initial content if they don't exist
    from models import Admin, Page
    from werkzeug.security import generate_password_hash
    
    # Create default admin if none exists
    if not Admin.query.first():
        admin = Admin(
            username='admin',
            password_hash=generate_password_hash('admin123')
        )
        db.session.add(admin)
    
    # Create default pages if they don't exist
    if not Page.query.filter_by(slug='home').first():
        home_page = Page(
            title='Welcome to Our School',
            slug='home',
            content='''
            <div class="hero-section text-center py-5">
                <h1 class="display-4">Welcome to Excellence Academy</h1>
                <p class="lead">Nurturing minds, building futures</p>
            </div>
            <div class="row">
                <div class="col-md-4">
                    <h3>Quality Education</h3>
                    <p>We provide world-class education with experienced faculty and modern facilities.</p>
                </div>
                <div class="col-md-4">
                    <h3>Holistic Development</h3>
                    <p>Our programs focus on academic excellence alongside character development.</p>
                </div>
                <div class="col-md-4">
                    <h3>Future Ready</h3>
                    <p>Preparing students for the challenges and opportunities of tomorrow.</p>
                </div>
            </div>
            '''
        )
        db.session.add(home_page)
    
    if not Page.query.filter_by(slug='about').first():
        about_page = Page(
            title='About Our School',
            slug='about',
            content='''
            <h2>Our History</h2>
            <p>Founded in 1985, Excellence Academy has been a cornerstone of quality education in our community for over three decades.</p>
            
            <h3>Our Mission</h3>
            <p>To provide exceptional education that empowers students to achieve their full potential and become responsible global citizens.</p>
            
            <h3>Our Vision</h3>
            <p>To be the leading educational institution that inspires innovation, creativity, and lifelong learning.</p>
            
            <h3>Our Values</h3>
            <ul>
                <li>Excellence in all endeavors</li>
                <li>Integrity and honesty</li>
                <li>Respect for diversity</li>
                <li>Commitment to community service</li>
                <li>Innovation and creativity</li>
            </ul>
            '''
        )
        db.session.add(about_page)
    
    if not Page.query.filter_by(slug='contact').first():
        contact_page = Page(
            title='Contact Us',
            slug='contact',
            content='''
            <div class="row">
                <div class="col-md-6">
                    <h3>Get in Touch</h3>
                    <p>We'd love to hear from you. Contact us for admissions, inquiries, or any questions.</p>
                    
                    <h4>Address</h4>
                    <p>123 Education Street<br>Learning City, LC 12345</p>
                    
                    <h4>Phone</h4>
                    <p>(555) 123-4567</p>
                    
                    <h4>Email</h4>
                    <p>info@excellenceacademy.edu</p>
                    
                    <h4>Office Hours</h4>
                    <p>Monday - Friday: 8:00 AM - 5:00 PM<br>Saturday: 9:00 AM - 2:00 PM</p>
                </div>
                <div class="col-md-6">
                    <h3>Admissions Office</h3>
                    <p>Ready to join our school community? Contact our admissions team.</p>
                    
                    <h4>Admissions Phone</h4>
                    <p>(555) 123-4568</p>
                    
                    <h4>Admissions Email</h4>
                    <p>admissions@excellenceacademy.edu</p>
                    
                    <h4>Campus Tours</h4>
                    <p>Available by appointment Monday through Friday</p>
                </div>
            </div>
            '''
        )
        db.session.add(contact_page)
    
    db.session.commit()
