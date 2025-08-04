from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, TextAreaField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Length
from wtforms.widgets import TextArea

class CKEditorWidget(TextArea):
    """Custom widget for CKEditor integration"""
    def __call__(self, field, **kwargs):
        kwargs.setdefault('class', 'form-control ckeditor')
        return super(CKEditorWidget, self).__call__(field, **kwargs)

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=64)])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class PageForm(FlaskForm):
    title = StringField('Page Title', validators=[DataRequired(), Length(min=1, max=200)])
    content = TextAreaField('Content', validators=[DataRequired()], widget=CKEditorWidget())
    background_image = FileField('Background Image', validators=[FileAllowed(['jpg', 'jpeg', 'png', 'gif'], 'Images only!')])
    submit = SubmitField('Save Changes')

class SchoolInfoForm(FlaskForm):
    name = StringField('School Name', validators=[DataRequired(), Length(min=1, max=200)])
    address = TextAreaField('Address')
    phone = StringField('Phone Number', validators=[Length(max=20)])
    email = StringField('Email Address', validators=[Length(max=120)])
    description = TextAreaField('School Description')
    logo_image = FileField('School Logo', validators=[FileAllowed(['jpg', 'jpeg', 'png', 'gif'], 'Images only!')])
    submit = SubmitField('Update Information')

class MediaUploadForm(FlaskForm):
    file = FileField('Choose File', validators=[DataRequired(), FileAllowed(['jpg', 'jpeg', 'png', 'gif', 'pdf', 'doc', 'docx'], 'Invalid file type!')])
    description = TextAreaField('Description')
    submit = SubmitField('Upload File')
