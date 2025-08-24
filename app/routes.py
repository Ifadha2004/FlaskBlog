# routes.py: manages the core functionalities - user registration, login, logout, post creation, editing, and deletion.
import os
from flask import Blueprint, render_template, url_for, flash, redirect, request, current_app
from app import db, bcrypt
from app.models import Post, User  # Importing the Post and User models
from app.forms import PostForm, RegistrationForm, LoginForm
from datetime import datetime
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.utils import secure_filename

# Create a Blueprint named 'main'
bp = Blueprint('main', __name__)

# User registration route
@bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))

    form = RegistrationForm()
    if form.validate_on_submit():
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        user = User(username=form.username.data, email=form.email.data, password=hashed_password)
        db.session.add(user)
        db.session.commit()
        flash('Your account has been created! You are now able to log in', 'success')
        return redirect(url_for('main.login'))
    return render_template('register.html', form=form)

# User login route
@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))

    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            login_user(user, remember=form.remember.data)
            flash('You have been logged in!', 'success')
            return redirect(url_for('main.home'))
        else:
            flash('Login Unsuccessful. Please check email and password', 'danger')
    return render_template('login.html', form=form)

# User logout route
@bp.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('main.login'))

# Home route
@bp.route('/', methods=['GET', 'POST'])
def home():
    if not current_user.is_authenticated:
        return redirect(url_for('main.login'))

    posts = Post.query.all()  # Fetch all posts from the database
    form = PostForm()  # Form to create or edit posts

    if form.validate_on_submit():
        post = Post(title=form.title.data, content=form.content.data, author=current_user.username)  # Set the author
        db.session.add(post)
        db.session.commit()
        flash('Your post has been created!', 'success')
        return redirect(url_for('main.home'))

    return render_template('home.html', form=form, posts=posts)

# Image saving function
def save_image(form_image):
    random_hex = os.urandom(8).hex()
    _, f_ext = os.path.splitext(form_image.filename)
    image_fn = random_hex + f_ext
    image_path = os.path.join(current_app.root_path, 'static/post_images', image_fn)
    form_image.save(image_path)
    return image_fn

# Route for creating a new post
@bp.route('/new_post', methods=['GET', 'POST'])
def new_post():
    form = PostForm()  # Instantiate the PostForm object
    if form.validate_on_submit():
        image_file = save_image(form.image.data) if form.image.data else 'default.jpg'
        post = Post(title=form.title.data, content=form.content.data, image_file=image_file,
                    author=current_user.username, category=form.category.data)
        db.session.add(post)
        db.session.commit()
        flash('Your post has been created!', 'success')
        return redirect(url_for('main.home'))
    return render_template('home.html', form=form)  # Ensure you render the correct template

# Route for editing an existing post
@bp.route("/post/<int:post_id>/edit", methods=['POST'])
def edit_post(post_id):
    post = Post.query.get_or_404(post_id)

    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        category = request.form['category']
        image = request.files.get('image')  # Changed to get method

        if title and content and category:
            post.title = title
            post.content = content
            post.category = category

            # Check if a new image has been uploaded
            if image:
                image_file = save_image(image)
                post.image_file = image_file

            post.updated_date = datetime.utcnow()
            db.session.commit()
            flash('Your post has been updated!', 'success')
        else:
            flash('All fields are required.', 'danger')

    return redirect(url_for('main.home'))

# Route for deleting a post
@bp.route("/post/<int:post_id>/delete", methods=['POST'])
def delete_post(post_id):
    post = Post.query.get_or_404(post_id)
    db.session.delete(post)
    db.session.commit()
    flash('Your post has been deleted!', 'success')
    return redirect(url_for('main.home'))

# Filter Post By category
@bp.route("/category/<string:category>")
def category_posts(category):
    posts = Post.query.filter_by(category=category).all()
    posts_data = [
        {
            'id': post.id,
            'title': post.title,
            'content': post.content,
            'author': post.author,
            'date_posted': post.date_posted
        } for post in posts
    ]
    return render_template('category_posts.html', category=category)
