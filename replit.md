# Excellence Academy School Website

## Overview

This is a Flask-based content management system for a school website called "Excellence Academy". The application provides a public-facing website with editable content pages and an admin interface for content management. It features a clean, responsive design using Bootstrap with dark theme support, enhanced with image uploading capabilities and beautiful visual enhancements.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Backend Architecture
- **Framework**: Flask (Python web framework)
- **Database**: SQLAlchemy ORM with support for SQLite (default) and PostgreSQL via environment variables
- **Session Management**: Flask sessions with configurable secret keys
- **Form Handling**: Flask-WTF with WTForms for form validation and CSRF protection
- **Authentication**: Basic password hashing using Werkzeug security utilities

### Frontend Architecture
- **Template Engine**: Jinja2 (Flask's default)
- **CSS Framework**: Bootstrap 5 with dark theme support
- **Icons**: Font Awesome 6.4.0
- **Rich Text Editor**: CKEditor 5 for content editing
- **Responsive Design**: Mobile-first approach using Bootstrap's grid system

### Database Schema
The application uses four main models:
- **Admin**: Stores administrator credentials with password hashing
- **Page**: Manages website content with slug-based routing and background images
- **SchoolInfo**: Stores school contact and general information with logo support
- **Media**: Manages uploaded files (images, documents) with metadata

## Key Components

### Public Website
- **Home Page** (`/`): Dynamic content from database with fallback static content
- **About Page** (`/about`): School information with additional static sections
- **Contact Page** (`/contact`): Contact information and contact form interface
- **Navigation**: Responsive navbar with active state indicators

### Admin Panel
- **Authentication System**: Login/logout functionality with session management
- **Content Management**: CRUD operations for website pages with background image support
- **Rich Text Editing**: CKEditor integration for WYSIWYG content editing
- **Media Manager**: Upload and manage images and documents with file type detection
- **School Information Management**: Logo upload and school details editing
- **Dashboard**: Overview of all manageable content with quick actions

### Form System
- **Login Form**: Admin authentication
- **Page Form**: Content editing with CKEditor widget and background image upload
- **School Info Form**: School details management with logo upload
- **Media Upload Form**: File uploading with description and validation
- **Custom Widgets**: CKEditor integration for rich text editing

## Data Flow

1. **Public Access**: Users visit public routes (`/`, `/about`, `/contact`) which query the database for page content
2. **Admin Authentication**: Admins log in via `/admin/login`, creating a server-side session
3. **Content Management**: Authenticated admins can edit pages through the dashboard
4. **Database Updates**: Changes are persisted to the database with automatic timestamp updates
5. **Real-time Reflection**: Public pages immediately reflect database changes

## External Dependencies

### CDN Resources
- **Bootstrap CSS**: `bootstrap-agent-dark-theme.min.css` from Replit CDN
- **Font Awesome**: Version 6.4.0 for icons
- **CKEditor 5**: Version 39.0.1 for rich text editing

### Python Packages
- **Flask**: Web framework and core functionality
- **Flask-SQLAlchemy**: Database ORM and management
- **Flask-WTF**: Form handling, CSRF protection, and file uploads
- **WTForms**: Form validation and rendering
- **Werkzeug**: Password hashing, security utilities, and file handling
- **Gunicorn**: WSGI HTTP Server for production deployment

## Deployment Strategy

### Environment Configuration
- **Database URL**: Configurable via `DATABASE_URL` environment variable (defaults to SQLite)
- **Session Secret**: Configurable via `SESSION_SECRET` environment variable
- **Debug Mode**: Enabled in development, should be disabled in production

### Database Initialization
- **Auto-creation**: Tables are created automatically on first run
- **Default Admin**: Creates default admin user (username: 'admin', password: 'admin123') if none exists
- **Connection Pooling**: Configured for production use with connection recycling

### Production Considerations
- **Proxy Support**: ProxyFix middleware configured for reverse proxy deployments
- **Logging**: Debug logging enabled (should be adjusted for production)
- **Host Binding**: Configured to bind to all interfaces (0.0.0.0:5000)

### Security Features
- **Password Hashing**: Werkzeug's secure password hashing
- **CSRF Protection**: Flask-WTF provides CSRF tokens
- **Session Security**: Configurable session secret keys
- **Input Validation**: WTForms validation on all user inputs

## Recent Changes (July 25, 2025)

### Image Upload System
- Added file upload functionality for page backgrounds and school logos
- Created Media model for managing uploaded files with metadata
- Implemented secure file handling with UUID-based filenames
- Added file type validation and size limits (16MB max)

### Enhanced Design System
- Implemented background image support for pages with overlay effects
- Added smooth animations and transitions throughout the interface
- Enhanced button styling with hover effects and improved typography
- Created media gallery with thumbnail previews and copy-to-clipboard functionality
- Improved responsive design for mobile devices

### New Admin Features
- Media Manager for uploading and managing files
- Background image selection for individual pages
- Logo upload for school branding
- Enhanced dashboard with quick action buttons
- Improved form validation and error handling

### Technical Improvements
- Added file upload configuration with proper security measures
- Implemented PostgreSQL database schema changes for new features
- Enhanced CSS with modern design patterns and animations
- Improved template structure with conditional background image rendering

The application is designed to be easily deployable on platforms like Replit, Heroku, or any Python hosting service with minimal configuration changes.