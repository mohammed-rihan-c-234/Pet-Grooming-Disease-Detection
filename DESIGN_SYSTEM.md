# PawSprout - Design System Reference

## Color System

### Primary Colors
```
Teal/Turquoise (Primary Action)
- Color: #00BFA5
- RGB: rgb(0, 191, 165)
- Used for: Buttons, links, primary accents, status confirmed

Darker Teal
- Color: #00897B
- Used for: Button hover states, darker accents
```

### Secondary Colors
```
Red (Alerts/Decline)
- Color: #FF6B6B
- Used for: Decline buttons, error messages, alerts

Dark Gray/Black
- Color: #1a1a1a
- Used for: Text, dark backgrounds, borders

Light Gray
- Color: #f5f7fa
- Used for: Page backgrounds, light containers
```

### Status Colors
```
Pending: #FFB800 (Orange/Gold)
Confirmed: #4CAF50 (Green)
Declined: #FF6B6B (Red)
Completed: #2196F3 (Blue)
```

## Typography Scale

```
Heading 1 (H1):
- Size: 3rem (48px)
- Weight: 800
- Usage: Page titles, hero headings

Heading 2 (H2):
- Size: 2rem (32px)
- Weight: 800
- Usage: Section titles

Heading 3 (H3):
- Size: 1.5rem (24px)
- Weight: 700
- Usage: Card titles, subsection headers

Heading 4 (H4):
- Size: 1.3rem (21px)
- Weight: 700
- Usage: Form section titles

Body Text:
- Size: 0.95rem (15px)
- Weight: 400
- Line Height: 1.5

Small Text:
- Size: 0.85rem (13.6px)
- Weight: 400
- Usage: Help text, labels

Label Text:
- Size: 0.95rem (15px)
- Weight: 600
- Usage: Form labels

Button Text:
- Size: 1rem (16px)
- Weight: 600-700
- Usage: Action buttons
```

## Spacing System

```
xs: 5px
sm: 10px
md: 15px
lg: 20px
xl: 25px
2xl: 30px
3xl: 40px
4xl: 60px
5xl: 80px
```

## Shadow System

```
Small Shadow:
box-shadow: 0 2px 10px rgba(0,0,0,0.1);

Medium Shadow:
box-shadow: 0 5px 20px rgba(0,0,0,0.08);

Large Shadow:
box-shadow: 0 15px 40px rgba(0,0,0,0.12);

Hover Shadow (enhanced):
box-shadow: 0 20px 40px rgba(0,0,0,0.15);

Primary Color Shadow:
box-shadow: 0 10px 25px rgba(0, 191, 165, 0.3);
```

## Border Radius

```
Small: 8px
Medium: 10px
Large: 15px
Extra Large: 20px
Full: 50% (pills, badges)
```

## Component Specifications

### Button States

**Primary Button**
```css
.btn-primary {
    background: #00BFA5;
    color: white;
    padding: 12px 25px;
    border-radius: 10px;
    font-weight: 600;
    transition: all 0.3s ease;
}

.btn-primary:hover {
    background: #00897B;
    transform: translateY(-2px);
    box-shadow: 0 10px 25px rgba(0, 191, 165, 0.3);
}

.btn-primary:active {
    transform: translateY(0);
}
```

**Secondary Button**
```css
.btn-secondary {
    background: white;
    color: #1a1a1a;
    border: 2px solid #e0e0e0;
    padding: 12px 25px;
    border-radius: 10px;
    font-weight: 600;
    transition: all 0.3s ease;
}

.btn-secondary:hover {
    border-color: #00BFA5;
    background: #f0fdfb;
    color: #00BFA5;
}
```

### Card Component

```css
.card {
    background: white;
    border-radius: 15px;
    padding: 25px;
    box-shadow: 0 5px 20px rgba(0,0,0,0.08);
    border: 1px solid #f0f0f0;
    transition: all 0.3s ease;
}

.card:hover {
    transform: translateY(-5px);
    box-shadow: 0 15px 40px rgba(0,0,0,0.12);
}
```

### Input Component

```css
.form-control {
    width: 100%;
    padding: 12px 15px;
    border: 2px solid #e0e0e0;
    border-radius: 10px;
    font-size: 0.95rem;
    font-family: 'Poppins', sans-serif;
    transition: all 0.3s ease;
}

.form-control:focus {
    outline: none;
    border-color: #00BFA5;
    box-shadow: 0 0 0 4px rgba(0, 191, 165, 0.1);
}
```

### Status Badge

```css
.status-badge {
    display: inline-block;
    padding: 8px 15px;
    border-radius: 20px;
    font-size: 0.85rem;
    font-weight: 700;
    text-transform: uppercase;
}

.status-pending {
    background: #fff3cd;
    color: #856404;
}

.status-confirmed {
    background: #d4edda;
    color: #155724;
}

.status-declined {
    background: #f8d7da;
    color: #721c24;
}

.status-completed {
    background: #d1ecf1;
    color: #0c5460;
}
```

### Hero Section

```css
.hero-section {
    background: linear-gradient(135deg, #1a1a2e 0%, #0f3460 100%);
    color: white;
    padding: 60px 0;
    border-radius: 20px;
    overflow: hidden;
    position: relative;
}

.hero-section::before {
    content: '';
    position: absolute;
    top: -50%;
    right: -10%;
    width: 600px;
    height: 600px;
    background: rgba(0, 191, 165, 0.1);
    border-radius: 50%;
    animation: float 6s ease-in-out infinite;
}

@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(20px); }
}
```

### Gradient Backgrounds

**Primary Gradient**
```css
background: linear-gradient(135deg, #00BFA5 0%, #00897B 100%);
```

**Dark Gradient**
```css
background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%);
```

**Light Gradient**
```css
background: linear-gradient(135deg, #f5f7fa 0%, #ffffff 100%);
```

## Animations

### Fade In
```css
@keyframes fadeInDown {
    from {
        opacity: 0;
        transform: translateY(-30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}
```

### Slide In
```css
@keyframes slideIn {
    from {
        opacity: 0;
        transform: translateX(-20px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}
```

### Scale
```css
@keyframes scaleUp {
    from {
        opacity: 0;
        transform: scale(0.95);
    }
    to {
        opacity: 1;
        transform: scale(1);
    }
}
```

## Responsive Breakpoints

```
Mobile: 0px - 575px
Tablet: 576px - 991px
Desktop: 992px - 1199px
Large: 1200px+
```

## Accessibility

- **Color Contrast**: WCAG AA compliant (4.5:1 ratio for text)
- **Font Size**: Minimum 16px for body text
- **Touch Targets**: Minimum 44x44px for interactive elements
- **Focus States**: Visible focus indicators on all interactive elements

## Best Practices

1. **Use CSS Variables**: Define reusable color and size variables
2. **Consistency**: Use the same spacing and sizing patterns throughout
3. **Accessibility**: Always provide focus states and sufficient contrast
4. **Performance**: Minimize CSS and avoid unnecessary re-renders
5. **Mobile First**: Design for mobile, then enhance for larger screens
6. **Semantic HTML**: Use proper semantic tags for better accessibility

## Font Implementation

```html
<!-- In base.html -->
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">

<style>
    * {
        font-family: 'Poppins', sans-serif;
    }
</style>
```

## Icon Usage

All icons from Font Awesome 5:
```html
<i class="fa fa-paw"></i>
<i class="fa fa-scissors"></i>
<i class="fa fa-calendar"></i>
<i class="fa fa-star"></i>
<i class="fa fa-star-o"></i>
```

For filled stars vs outline:
- Filled: `fa-star`
- Outline: `fa-star-o`

---

This design system ensures consistency across all pages and makes future development easier.
