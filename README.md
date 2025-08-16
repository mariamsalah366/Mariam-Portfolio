# Cybersecurity Portfolio - Render Deployment

Professional cybersecurity portfolio for Mariam Salah Abdelghany, built with Flask and optimized for Render deployment.

## 🚀 Features

- **Flask Backend** with production-ready configuration
- **Email Contact Forms** with SMTP integration
- **Bilingual USP Statement** (English/Arabic)
- **Cybersecurity-themed Design** with terminal interface
- **Error Handling** with custom 404/500 pages
- **Production Logging** and monitoring
- **Responsive Design** for all devices
- **Authentic Personal Data** - uses Mariam's actual contact info, experience, and projects
- **Complete Data Structure** - matches original Replit design exactly
- **Fixed Template Issues** - ready for immediate deployment

## 🛠️ Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Deployment**: Render.com
- **Email**: SMTP integration
- **Styling**: Custom CSS with cybersecurity theme

## 📦 Deployment to Render

### Option 1: One-Click Deploy
[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy)

### Option 2: Manual Deploy

1. **Fork/Upload to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial cybersecurity portfolio"
   git branch -M main
   git remote add origin https://github.com/[username]/[repo-name].git
   git push -u origin main
   ```

2. **Connect to Render**
   - Go to [Render.com](https://render.com)
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Render will auto-detect the `render.yaml` configuration

3. **Environment Variables** (Optional)
   Configure these for email functionality:
   ```
   SESSION_SECRET=your-secret-key (auto-generated)
   SMTP_SERVER=smtp.gmail.com
   SMTP_PORT=587
   SMTP_USERNAME=your-email@gmail.com
   SMTP_PASSWORD=your-app-password
   ```

4. **Deploy**
   - Click "Create Web Service"
   - Render will build and deploy automatically
   - Your portfolio will be live at `https://[service-name].onrender.com`

## 🔧 Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run locally
python app.py

# Visit: http://localhost:5000
```

## 📧 Email Configuration

For contact form functionality, set up SMTP:

### Gmail Setup:
1. Enable 2-factor authentication
2. Generate App Password
3. Set environment variables:
   - `SMTP_SERVER=smtp.gmail.com`
   - `SMTP_USERNAME=your-email@gmail.com`
   - `SMTP_PASSWORD=your-app-password`

### Other Email Providers:
- **Outlook**: `smtp-mail.outlook.com:587`
- **Yahoo**: `smtp.mail.yahoo.com:587`
- **SendGrid**: Configure API integration

## 📁 Project Structure

```
render_portfolio/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── render.yaml           # Render deployment config
├── templates/
│   ├── index.html        # Main portfolio template
│   ├── 404.html          # Custom 404 page
│   └── 500.html          # Custom 500 page
├── static/
│   ├── css/style.css     # All styling
│   ├── js/script.js      # Interactive features
│   ├── images/           # Profile photos
│   └── files/            # CV/Resume files
└── README.md
```

## 🎨 Customization

### Update Personal Information:
Edit the `portfolio_data` dictionary in `app.py`:
- Personal details
- Skills and expertise
- Experience timeline
- Contact information

### Styling:
- Modify `static/css/style.css` for design changes
- Update `static/js/script.js` for functionality
- Replace images in `static/images/`

## 🔒 Security Features

- **Session Security** with environment-based secret keys
- **Form Validation** with CSRF protection
- **Error Handling** with custom error pages
- **Input Sanitization** for contact forms
- **Production Logging** for monitoring

## 📊 Monitoring

Render provides built-in monitoring:
- Application logs
- Performance metrics
- Uptime monitoring
- Error tracking

## 🌐 Live Demo

Once deployed, your portfolio will be available at:
`https://[your-service-name].onrender.com`

---

© 2024 Mariam Salah Abdelghany | Professional Cybersecurity Portfolio