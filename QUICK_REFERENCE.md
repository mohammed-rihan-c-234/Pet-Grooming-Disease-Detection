# PawSprout - Quick Reference

## Project Overview
**PawSprout** is a pet grooming booking platform with:
- Pet owners who book grooming appointments
- Shop owners who manage appointments
- Admin dashboard for system management

## Key Directories

```
pet_grooming_project_django/
├── grooming/                  # Main app
│   ├── static/
│   │   ├── css/              # Bootstrap, Font Awesome, custom styles
│   │   ├── js/               # jQuery, Bootstrap JS, libraries
│   │   ├── img/              # Images
│   │   └── fonts/            # Font files
│   ├── templates/
│   │   ├── base.html         # Main template with navbar/footer
│   │   ├── grooming/         # App templates
│   │   │   ├── home.html
│   │   │   ├── booking.html
│   │   │   ├── appointments.html
│   │   │   └── owner_dashboard.html
│   │   └── registration/     # Auth templates
│   │       ├── login.html
│   │       └── signup.html
│   ├── models.py             # Database models
│   ├── views.py              # View logic
│   ├── urls.py               # URL routing
│   ├── forms.py              # Django forms
│   └── admin.py              # Admin configuration
├── pawsprout/                # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── manage.py                 # Django management script
└── db.sqlite3               # Database
```

## Running the Server

```bash
# Navigate to project directory
cd "e:\Star Innovations Projects\pet_grooming_project_django"

# Start server
python manage.py runserver

# Access at: http://127.0.0.1:8000/
```

## Creating a Superuser (Admin)

```bash
python manage.py createsuperuser

# Enter username, email, password
# Access admin at: http://127.0.0.1:8000/admin/
```

## Seeding Demo Data

```bash
# Load sample data
python manage.py seed_data
```

## User Types

### 1. Pet Owner (role='user')
- Browse available grooming shops
- Book appointments
- View appointment history
- Track booking status

### 2. Shop Owner (role='owner')
- Manage appointments
- Accept/Decline bookings
- Mark appointments as complete
- Own a shop account

### 3. Admin (role='admin' or is_superuser)
- Full system access
- Manage users
- Manage shops and services
- View all appointments

## URL Reference

| Page | URL | Method |
|------|-----|--------|
| Home | `/` | GET |
| Login | `/accounts/login/` | GET/POST |
| Logout | `/accounts/logout/` | POST |
| Sign Up | `/accounts/signup/` | GET/POST |
| Book Appointment | `/book/<shop_id>/` | GET/POST |
| My Appointments | `/appointments/` | GET |
| Owner Dashboard | `/owner/dashboard/` | GET/POST |
| Admin | `/admin/` | GET/POST |

## Database Models

### User
```python
- username (unique)
- email
- password
- role (user, owner, admin)
- pin (4-digit security code)
```

### Shop
```python
- owner (OneToOne with User)
- name
- address
- description
- distance
- rating
- reviews_count
```

### Appointment
```python
- user (ForeignKey to User)
- shop (ForeignKey to Shop)
- owner_name
- pet_name
- pet_type (ForeignKey to PetType)
- breed (ForeignKey to Breed)
- services (ManyToMany with Service)
- date
- time
- status (Pending, Confirmed, Declined, etc.)
- notes
```

### Service
```python
- pet_type (ForeignKey to PetType)
- name
- price
```

### PetType
```python
- name (Dog, Cat, Rabbit, etc.)
```

### Breed
```python
- pet_type (ForeignKey to PetType)
- name
```

## Color Palette Quick Reference

```
Primary (Teal):     #00BFA5  - Main buttons, links
Dark Teal:          #00897B  - Button hover
Red:                #FF6B6B  - Alerts, decline
Dark:               #1a1a1a  - Text, dark backgrounds
Light:              #f5f7fa  - Page backgrounds

Status Colors:
Pending:   #FFB800 (Orange)
Confirmed: #4CAF50 (Green)
Declined:  #FF6B6B (Red)
Completed: #2196F3 (Blue)
```

## Common CSS Classes

```css
/* Buttons */
.btn-primary         /* Teal button */
.btn-secondary       /* White button with border */
.btn-action          /* Action-specific button */
.btn-accept          /* Accept/confirm action */
.btn-decline         /* Decline action */
.btn-complete        /* Complete action */

/* Containers */
.card               /* White card with shadow */
.form-section       /* Grouped form section */
.hero-section       /* Hero banner */

/* Text */
.section-title      /* Large section title */
.primary-text       /* Colored text */
.status-badge       /* Status indicator */

/* Forms */
.form-group         /* Form field group */
.form-control       /* Input field */
.form-select        /* Select dropdown */
.error-text         /* Error message */
.help-text          /* Help text */
```

## Common Icons (Font Awesome)

```
fa-paw              Paws/pets
fa-scissors         Grooming/services
fa-calendar         Dates/appointments
fa-clock-o          Time
fa-map-marker       Location
fa-star             Rating (filled)
fa-star-o           Rating (outline)
fa-store            Shop
fa-check            Success
fa-times            Close
fa-user             User
fa-lock             Password
fa-sign-in          Login
fa-sign-out         Logout
fa-dashboard        Dashboard
fa-exclamation      Alert
```

## Form Submission Examples

### Add to Template
```html
<form method="post">
    {% csrf_token %}
    <!-- Form fields -->
    <button type="submit">Submit</button>
</form>
```

### Django View
```python
def my_view(request):
    if request.method == 'POST':
        # Process form data
        pass
    return render(request, 'template.html')
```

## Responsive Design Tips

```html
<!-- Mobile-first grid -->
<div class="row">
    <div class="col-md-6"><!-- 50% on tablet+ --></div>
    <div class="col-md-6"><!-- 50% on tablet+ --></div>
</div>

<!-- Container -->
<div class="container"><!-- 1200px max width --></div>
```

## Static Files

### CSS Reference
```html
<link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">
<link rel="stylesheet" href="{% static 'css/font-awesome.min.css' %}">
<link rel="stylesheet" href="{% static 'css/style.css' %}">
```

### JavaScript Reference
```html
<script src="{% static 'js/jquery-1.12.4.min.js' %}"></script>
<script src="{% static 'js/bootstrap.min.js' %}"></script>
<script src="{% static 'js/main.js' %}"></script>
```

## Debugging Tips

### Check Server Logs
- Watch terminal where `python manage.py runserver` is running
- Look for error messages and tracebacks

### Django Debug Toolbar
```python
# Add to INSTALLED_APPS in settings.py
'debug_toolbar'

# Useful for checking database queries and templates
```

### Browser DevTools
- F12 to open DevTools
- Check Console for JavaScript errors
- Check Network for failed asset loads
- Check Elements for HTML structure

### Common Issues

**Issue**: Styles not loading
**Solution**: Clear browser cache, check static file path

**Issue**: Icons not showing
**Solution**: Verify Font Awesome CSS is linked, check icon class name

**Issue**: Form not submitting
**Solution**: Check CSRF token, verify method="POST", check form action

**Issue**: 404 on page
**Solution**: Check URL in urls.py, verify view exists, check template path

## Development Workflow

1. **Make Changes**: Edit template or add code
2. **Save File**: Ctrl+S
3. **Refresh Browser**: F5 (or Ctrl+R)
4. **Check Result**: Verify changes
5. **Debug**: If errors, check console and logs

## Performance Optimization

### Images
- Use PNG for graphics, JPG for photos
- Compress images before uploading
- Use appropriate sizes

### CSS/JS
- Minimize CSS and JS for production
- Combine multiple files when possible
- Load JS at end of body

### Database
- Use select_related() for foreign keys
- Use prefetch_related() for reverse relations
- Limit database queries

## Useful Commands

```bash
# Run development server
python manage.py runserver

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files (production)
python manage.py collectstatic

# Run tests
python manage.py test

# Open Django shell
python manage.py shell

# Database backup (optional)
python manage.py dumpdata > backup.json

# Database restore (optional)
python manage.py loaddata backup.json
```

## Learning Resources

- Django Docs: https://docs.djangoproject.com/
- Bootstrap Docs: https://getbootstrap.com/docs/
- Font Awesome: https://fontawesome.com/
- Poppins Font: https://fonts.google.com/specimen/Poppins

## Support Documentation

1. **DESIGN_SYSTEM.md** - Color, typography, components
2. **DESIGN_GUIDE.md** - Development guidelines
3. **DESIGN_RESTRUCTURING_SUMMARY.md** - What was changed
4. **IMPLEMENTATION_CHECKLIST.md** - Completion status

---

**Last Updated**: January 31, 2026
**Status**: ✅ Live and Functional
