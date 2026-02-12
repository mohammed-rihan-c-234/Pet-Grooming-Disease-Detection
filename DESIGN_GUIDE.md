# PawSprout - New Design Implementation Guide

## Quick Start

### Running the Application
```bash
cd "e:\Star Innovations Projects\pet_grooming_project_django"
python manage.py runserver
```

Visit: http://127.0.0.1:8000/

## Design System

### Color Palette
```css
:root {
    --primary-color: #00BFA5;      /* Teal - Primary buttons, links */
    --secondary-color: #FF6B6B;    /* Red - Alerts, decline actions */
    --dark-color: #1a1a1a;         /* Dark - Text, backgrounds */
    --light-color: #f8f9fa;        /* Light - Light backgrounds */
    --text-color: #333;            /* General text color */
}
```

### Typography
- **Font Family**: Poppins (from Google Fonts)
- **Font Weights**: 300, 400, 500, 600, 700, 800
- **Default Font Size**: 0.95rem (15px)
- **Headings**: Use font-weight 700-800

### Component Styles

#### Buttons
```html
<!-- Primary Button -->
<button class="btn-primary btn-rounded">Action</button>

<!-- Action Buttons -->
<button class="btn-action btn-accept">Accept</button>
<button class="btn-action btn-decline">Decline</button>
<button class="btn-action btn-complete">Complete</button>
```

#### Cards
All cards use consistent styling:
- Border-radius: 15px
- Box-shadow: 0 5px 20px rgba(0,0,0,0.08)
- Hover effect: translateY(-5px) with enhanced shadow

#### Forms
```html
<div class="form-group">
    <label for="fieldName">Field Label</label>
    <input type="text" class="form-control" placeholder="Placeholder">
</div>
```

### Navigation Structure
- Home: `/` (index)
- Login: `/accounts/login/`
- Signup: `/accounts/signup/`
- My Bookings: `/appointments/` (logged-in users)
- Dashboard: `/owner/dashboard/` (shop owners)

## Template Customization

### Adding a New Page

1. **Create Template File**
```html
{% extends 'base.html' %}

{% block title %}Page Title - PawSprout{% endblock %}

{% block content %}
<!-- Your content here -->
{% endblock %}
```

2. **Add Custom Styles in `<style>` Tag**
```html
{% block content %}
<style>
    .custom-class {
        background: linear-gradient(135deg, #00BFA5 0%, #00897B 100%);
        /* Your styles */
    }
</style>
<!-- Content -->
{% endblock %}
```

3. **Use Consistent Components**
- Hero sections: gradient background with dark color
- Cards: white background with shadow and hover effect
- Buttons: use primary color (#00BFA5)
- Status badges: color-coded (pending=orange, confirmed=green, declined=red)

## Asset Management

### CSS Files
Located in: `grooming/static/css/`
- bootstrap.min.css
- font-awesome.min.css
- style.css (template main styles)
- responsive.css

### JavaScript Files
Located in: `grooming/static/js/`
- jquery-1.12.4.min.js
- bootstrap.min.js
- owl.carousel.min.js
- main.js

### Images
Located in: `grooming/static/img/`
- Organized by category (banner, service, team, etc.)

### Fonts
Located in: `grooming/static/fonts/`

## Common Patterns

### Hero Section
```html
<style>
    .hero-section {
        background: linear-gradient(135deg, #1a1a2e 0%, #0f3460 100%);
        color: white;
        padding: 60px 0;
        border-radius: 20px;
    }
</style>
```

### Status Badge
```html
<span class="status-badge status-pending">Pending</span>
<!-- Classes: status-pending, status-confirmed, status-declined, status-completed -->
```

### Section Title
```html
<h2 class="section-title">Main Title <span class="primary-text">Highlighted</span></h2>
```

### Form Section
```html
<div class="form-section">
    <h3 class="form-section-title">
        <i class="fa fa-icon"></i> Section Title
    </h3>
    <!-- Form fields -->
</div>
```

## Responsive Design

### Bootstrap Grid
```html
<div class="row">
    <div class="col-md-6"><!-- 50% on md and up --></div>
    <div class="col-md-6"><!-- 50% on md and up --></div>
</div>
```

### Mobile-First Approach
- Mobile: 100% width by default
- Tablet (768px+): col-md-*
- Desktop (992px+): col-lg-*

## Font Awesome Icons

Common icons used:
- `fa-paw` - Pet/paws
- `fa-scissors` - Grooming/services
- `fa-calendar` - Appointments/dates
- `fa-clock-o` - Time
- `fa-map-marker` - Location
- `fa-star` - Rating
- `fa-store` - Shop
- `fa-check` - Success/confirm
- `fa-times` - Close/decline
- `fa-user` - User
- `fa-lock` - Password/security
- `fa-sign-in` - Login
- `fa-sign-out` - Logout

## Development Tips

### Adding Animations
```css
@keyframes slideIn {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.animated-element {
    animation: slideIn 0.3s ease;
}
```

### Creating Gradient Buttons
```html
<style>
    .btn-gradient {
        background: linear-gradient(135deg, #00BFA5 0%, #00897B 100%);
        color: white;
        border: none;
        padding: 12px 25px;
        border-radius: 10px;
        font-weight: 600;
        cursor: pointer;
    }
    
    .btn-gradient:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 25px rgba(0, 191, 165, 0.3);
    }
</style>
```

### Empty States
```html
<div class="no-items">
    <i class="fa fa-icon" style="font-size: 60px; color: #ccc;"></i>
    <h3>No Items Found</h3>
    <p>Description of empty state</p>
    <a href="#" class="btn-primary">Action Button</a>
</div>
```

## Browser Compatibility

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Mobile browsers (iOS Safari, Chrome Mobile)

## Performance Optimization

1. **Images**: Use optimized formats and sizes
2. **CSS**: Minimize CSS and combine files when possible
3. **JavaScript**: Load scripts at the end of body
4. **Caching**: Enable browser caching for static files

## Troubleshooting

### Styles Not Loading
1. Run `python manage.py collectstatic` (production)
2. Check static files path in settings.py
3. Clear browser cache (Ctrl+Shift+Delete)

### Icons Not Showing
1. Verify Font Awesome CSS is loaded
2. Check icon class name spelling
3. Ensure `<i>` tags have `fa` and `fa-icon` classes

### Responsive Issues
1. Check viewport meta tag in base.html
2. Verify Bootstrap grid classes are used
3. Test with browser DevTools mobile view

## Database Models (Unchanged)

Your existing models remain intact:
- User (custom with roles)
- Shop
- Appointment
- Service
- PetType
- Breed

All relationships and functionality preserved.

## Future Enhancements

Suggested features to add:
1. User profile page
2. Shop owner profile settings
3. Service management interface
4. Customer reviews/ratings
5. Appointment notifications
6. Payment integration
7. Pet health records
8. Prescription tracking
9. Photo gallery of grooming work
10. Loyalty rewards system

---

For questions or issues, check the DESIGN_RESTRUCTURING_SUMMARY.md file.
