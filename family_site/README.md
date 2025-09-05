A modern family website built with Django, Tailwind CSS, and JavaScript.
It allows family members to upload and share photos and articles in real-time, creating a central hub for memories and stories.

🚀 Features

📸 Family Gallery – Upload and display images instantly.

📝 Articles Section – Share family stories and updates.

⚡ Realtime Updates – AJAX-powered uploads (no page reloads).

📱 Mobile Responsive – Styled with Tailwind for modern, adaptive design.

🎨 Theme Colors – Uses luminous green and blue.

🏗️ Project Structure
family_site/
│── family_site/
│   │── settings.py
│   │── urls.py
│   │── wsgi.py
│
│── home/
│   │── models.py        # Gallery & Article models
│   │── forms.py         # Upload forms
│   │── views.py         # Handles uploads & AJAX responses
│   │── templates/home/  
│   │   └── index.html   # Tailwind + JS frontend
│   │── static/          # Custom JS/CSS if needed
│
│── media/               # Uploaded images
│── manage.py