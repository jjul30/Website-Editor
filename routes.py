from flask import render_template, request, redirect, url_for, flash, session, abort
from werkzeug.security import check_password_hash
from werkzeug.utils import secure_filename
from app import app, db
from models import Page, Admin, SchoolInfo, Media
from forms import LoginForm, PageForm, SchoolInfoForm, MediaUploadForm
import logging
import os
import uuid

def save_uploaded_file(file):
    """Save uploaded file and return filename"""
    if file and file.filename:
        # Generate unique filename
        file_ext = os.path.splitext(secure_filename(file.filename))[1]
        filename = str(uuid.uuid4()) + file_ext
        
        # Save file
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        return filename
    return None

# Public routes
@app.route('/')
def index():
    page = Page.query.filter_by(slug='home').first()
    if not page:
        # Fallback content if page doesn't exist
        page = Page(title='Welcome', content='<h1>Welcome to our school website</h1>')
    return render_template('index.html', page=page)

@app.route('/about')
def about():
    page = Page.query.filter_by(slug='about').first()
    if not page:
        page = Page(title='About Us', content='<h1>About our school</h1>')
    return render_template('about.html', page=page)

@app.route('/contact')
def contact():
    page = Page.query.filter_by(slug='contact').first()
    if not page:
        page = Page(title='Contact Us', content='<h1>Contact our school</h1>')
    return render_template('contact.html', page=page)

# Admin routes
@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if 'admin_id' in session:
        return redirect(url_for('admin_dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        admin = Admin.query.filter_by(username=form.username.data).first()
        if admin and check_password_hash(admin.password_hash, form.password.data):
            session['admin_id'] = admin.id
            flash('Login successful!', 'success')
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid username or password.', 'danger')
    
    return render_template('admin/login.html', form=form)

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_id', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

@app.route('/admin/dashboard')
def admin_dashboard():
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    pages = Page.query.all()
    school_info = SchoolInfo.query.first()
    media_files = Media.query.order_by(Media.upload_date.desc()).all()
    return render_template('admin/dashboard.html', pages=pages, school_info=school_info, media_files=media_files)

@app.route('/admin/edit_page/<slug>', methods=['GET', 'POST'])
def edit_page(slug):
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    page = Page.query.filter_by(slug=slug).first()
    if not page:
        abort(404)
    
    form = PageForm(obj=page)
    if form.validate_on_submit():
        page.title = form.title.data
        page.content = form.content.data
        
        # Handle background image upload
        if form.background_image.data:
            filename = save_uploaded_file(form.background_image.data)
            if filename:
                page.background_image = filename
        
        db.session.commit()
        flash(f'Page "{page.title}" has been updated successfully!', 'success')
        return redirect(url_for('admin_dashboard'))
    
    return render_template('admin/edit_page.html', form=form, page=page)

@app.route('/admin/school_info', methods=['GET', 'POST'])
def edit_school_info():
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    school_info = SchoolInfo.query.first()
    if not school_info:
        school_info = SchoolInfo(name="Excellence Academy")
        db.session.add(school_info)
        db.session.commit()
    
    form = SchoolInfoForm(obj=school_info)
    if form.validate_on_submit():
        school_info.name = form.name.data
        school_info.address = form.address.data
        school_info.phone = form.phone.data
        school_info.email = form.email.data
        school_info.description = form.description.data
        
        # Handle logo image upload
        if form.logo_image.data:
            filename = save_uploaded_file(form.logo_image.data)
            if filename:
                school_info.logo_image = filename
        
        db.session.commit()
        flash('School information has been updated successfully!', 'success')
        return redirect(url_for('admin_dashboard'))
    
    return render_template('admin/edit_school_info.html', form=form)

@app.route('/admin/media', methods=['GET', 'POST'])
def manage_media():
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    form = MediaUploadForm()
    if form.validate_on_submit():
        filename = save_uploaded_file(form.file.data)
        if filename:
            # Determine file type
            file_ext = os.path.splitext(filename)[1].lower()
            if file_ext in ['.jpg', '.jpeg', '.png', '.gif']:
                file_type = 'image'
            elif file_ext in ['.pdf']:
                file_type = 'document'
            else:
                file_type = 'other'
            
            # Save to database
            media = Media(
                filename=filename,
                original_filename=secure_filename(form.file.data.filename),
                file_type=file_type,
                description=form.description.data
            )
            db.session.add(media)
            db.session.commit()
            flash('File uploaded successfully!', 'success')
            return redirect(url_for('manage_media'))
    
    media_files = Media.query.order_by(Media.upload_date.desc()).all()
    return render_template('admin/media.html', form=form, media_files=media_files)

# Error handlers
@app.errorhandler(404)
def page_not_found(error):
    return render_template('layout.html', error_message='Page not found'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('layout.html', error_message='Internal server error'), 500
