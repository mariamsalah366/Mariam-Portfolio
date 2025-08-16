import os
import logging
from flask import Flask, render_template, request, flash, redirect, url_for, send_from_directory
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import smtplib

# Configure logging
logging.basicConfig(level=logging.DEBUG)

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key-change-in-production")

# Import portfolio data from external file
from data import portfolio_data

# Rest of the file remains the same


@app.route('/')
def index():
    return render_template('index.html', data=portfolio_data)

@app.route('/download-cv')
def download_cv():
    return redirect(url_for('static', filename='files/cv.pdf'))

@app.route('/contact', methods=['POST'])
def contact():
    try:
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')
        
        if not all([name, email, subject, message]):
            flash('Please fill in all fields.', 'error')
            return redirect(url_for('index') + '#contact')
        
        # Email validation
        if '@' not in email or '.' not in email:
            flash('Please enter a valid email address.', 'error')
            return redirect(url_for('index') + '#contact')
        
        # Send email (configure SMTP settings in environment variables)
        smtp_server = os.environ.get('SMTP_SERVER')
        smtp_port = os.environ.get('SMTP_PORT', '587')
        smtp_username = os.environ.get('SMTP_USERNAME')
        smtp_password = os.environ.get('SMTP_PASSWORD')
        
        if all([smtp_server, smtp_username, smtp_password]):
            try:
                msg = MIMEMultipart()
                msg['From'] = smtp_username
                msg['To'] = portfolio_data['personal_info']['email']
                msg['Subject'] = f"Portfolio Contact: {subject}"
                
                body = f"""
New contact form submission:

Name: {name}
Email: {email}
Subject: {subject}

Message:
{message}
                """
                
                msg.attach(MIMEText(body, 'plain'))
                
                server = smtplib.SMTP(smtp_server, int(smtp_port))
                server.starttls()
                server.login(smtp_username, smtp_password)
                text = msg.as_string()
                server.sendmail(smtp_username, portfolio_data['personal_info']['email'], text)
                server.quit()
                
                flash('Thank you for your message! I will get back to you soon.', 'success')
                
            except Exception as e:
                logging.error(f"Email sending failed: {e}")
                flash('Message received! Email notification failed, but I will respond soon.', 'info')
        else:
            # Log the contact for manual follow-up
            logging.info(f"Contact form submission: {name} ({email}) - {subject}")
            flash('Thank you for your message! I will get back to you soon.', 'success')
        
    except Exception as e:
        logging.error(f"Contact form error: {e}")
        flash('An error occurred. Please try again later.', 'error')
    
    return redirect(url_for('index') + '#contact')

@app.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)