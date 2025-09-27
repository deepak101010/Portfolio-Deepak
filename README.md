# Deepak Keshri Portfolio Website

A modern, responsive portfolio website built with React + TypeScript frontend and FastAPI backend, showcasing the work and skills of Deepak Keshri, a Software/Full Stack Developer from Mumbai, India.

## 🚀 Features

- **Modern Design**: Clean, professional interface with smooth animations
- **Responsive Layout**: Optimized for desktop, tablet, and mobile devices
- **Interactive Components**: Typing animation, hover effects, and smooth scrolling
- **Contact Form**: Functional contact form with backend API integration
- **Real-time Validation**: Form validation and success/error feedback
- **Fast Performance**: Optimized React components and efficient CSS
- **Professional Sections**:
  - Hero section with typing animation
  - About section with personal info and education
  - Skills section with progress bars and technologies
  - Experience timeline with detailed work history
  - Projects showcase with links and descriptions
  - Certifications display
  - Contact form with social links

## 🛠️ Technology Stack

### Frontend
- **React 18** with TypeScript
- **Modern CSS** with CSS Grid and Flexbox
- **Font Awesome** icons
- **Google Fonts** (Inter)
- **Responsive Design** with CSS media queries

### Backend
- **FastAPI** (Python)
- **Pydantic** for data validation
- **JSON file storage** for contact messages
- **CORS middleware** for frontend integration
- **Email validation** for contact forms

## 📋 Prerequisites

- **Node.js** (v16 or higher)
- **Python** (3.8 or higher)
- **npm** or **yarn**
- **pip** (Python package installer)

## 🚀 Quick Start

### Option 1: Using Batch Files (Windows)

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd Portfolio-Deepak
   ```

2. **Start Backend**:
   ```bash
   start-backend.bat
   ```

3. **Start Frontend** (in a new terminal):
   ```bash
   start-frontend.bat
   ```

4. **Open your browser**:
   - Frontend: http://localhost:3000
   - Backend API: http://127.0.0.1:8000
   - API Documentation: http://127.0.0.1:8000/docs

### Option 2: Manual Setup

#### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the backend server**:
   ```bash
   cd app
   python main.py
   ```

#### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install Node.js dependencies**:
   ```bash
   npm install
   ```

3. **Start the development server**:
   ```bash
   npm start
   ```

## 📁 Project Structure

```
Portfolio-Deepak/
├── .env                          # Environment variables
├── .env.example                  # Environment template
├── messages.json                 # Contact form messages storage
├── README.md                     # This file
├── start-backend.bat            # Windows backend startup script
├── start-frontend.bat           # Windows frontend startup script
├── backend/                     # FastAPI backend
│   ├── app/
│   │   └── main.py             # FastAPI application
│   ├── requirements.txt        # Python dependencies
│   ├── start.ps1              # PowerShell startup script
│   └── start.sh               # Bash startup script
├── frontend/                   # React frontend
│   ├── public/
│   │   └── index.html         # HTML template
│   ├── src/
│   │   ├── App.tsx            # Main App component
│   │   ├── App.css            # Main stylesheet
│   │   └── components/        # React components
│   │       ├── Navbar.tsx
│   │       ├── Hero.tsx
│   │       ├── About.tsx
│   │       ├── Skills.tsx
│   │       ├── Experience.tsx
│   │       ├── Projects.tsx
│   │       ├── Certifications.tsx
│   │       ├── Contact.tsx
│   │       └── Footer.tsx
│   └── package.json           # Node.js dependencies
└── docs/                      # Documentation
```

## 🎨 Design Features

- **Dark Professional Theme**: Modern dark background with cyan/teal accent colors
- **Professional Navbar**: Fixed navigation with active section highlighting, brand logo, and mobile menu
- **Responsive Design**: Fully responsive across all device sizes (mobile, tablet, desktop)
- **Typography**: Inter font family for clean, professional appearance
- **Animations**: Smooth hover effects, typing animation, floating shapes, button interactions
- **Icons**: Font Awesome icons throughout the interface
- **Layout**: CSS Grid and Flexbox for responsive design
- **Visual Hierarchy**: Proper contrast ratios and visual separation
- **Micro-interactions**: Hover states, active states, and smooth transitions

## 📱 Responsive Design

The portfolio is fully responsive and tested on all devices:
- **Large Desktop**: 1400px and above (full layout)
- **Desktop**: 1024px - 1399px (optimized layout)
- **Tablet**: 768px - 1023px (stacked sections, mobile menu)
- **Mobile**: 480px - 767px (single column, mobile-first)
- **Small Mobile**: Below 480px (minimal layout, essential content)

### Responsive Features:
- **Adaptive Navbar**: Desktop horizontal menu → Mobile slide-out menu
- **Flexible Grid Layouts**: Auto-adjusting columns based on screen size
- **Touch-Friendly Interactions**: Optimized buttons and touch targets
- **Readable Typography**: Scalable font sizes for all screen sizes
- **Optimized Images**: Responsive images and icons
- **Mobile Menu**: Professional slide-out menu with social links

## 🔧 API Endpoints

### Backend API (http://127.0.0.1:8000)

- `GET /` - API information and available endpoints
- `GET /health` - Health check endpoint
- `POST /contact` - Submit contact form data
- `GET /messages` - Retrieve all contact messages
- `GET /messages/{id}` - Retrieve specific message by ID
- `DELETE /messages/{id}` - Delete specific message by ID

### Contact Form Data Structure

```json
{
  "name": "string",
  "email": "string", 
  "message": "string",
  "phone": "string (optional)"
}
```

## 🧪 Testing

### Manual Testing Checklist

- [ ] Frontend loads without errors on http://localhost:3000
- [ ] All navigation links work (smooth scrolling)
- [ ] Hero section typing animation works
- [ ] All sections render correctly with proper styling
- [ ] Contact form accepts and validates input
- [ ] Contact form submits data to backend successfully
- [ ] Success/error messages display properly
- [ ] Backend API responds at http://127.0.0.1:8000
- [ ] Messages are stored in messages.json file
- [ ] Mobile responsive design works on small screens
- [ ] All external links open in new tabs

### API Testing

Test the backend API using curl or Postman:

```bash
# Test health endpoint
curl http://127.0.0.1:8000/health

# Test contact form submission
curl -X POST http://127.0.0.1:8000/contact \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test User",
    "email": "test@example.com", 
    "message": "Test message",
    "phone": "+91 9999999999"
  }'

# Get all messages
curl http://127.0.0.1:8000/messages
```

## 🚀 Deployment

### Frontend Deployment
```bash
cd frontend
npm run build
# Deploy the 'build' folder to your hosting service
```

### Backend Deployment
- Update CORS origins in main.py for your domain
- Set up environment variables for production
- Use a production WSGI server like Gunicorn
- Configure your server to serve the FastAPI application

## 👨‍💻 About Deepak Keshri

- **Role**: Software/Full Stack Developer
- **Location**: Mumbai, India  
- **Experience**: 2+ years in frontend development
- **Education**: B.Sc. Information Technology (CGPA: 8.51)
- **Specializations**: React.js, Vue.js, Next.js, Modern Web Technologies

### Contact Information
- **Email**: deepakkeshri263@gmail.com
- **Phone**: +91 9322129567
- **GitHub**: [github.com/deepak101010](https://github.com/deepak101010)
- **LinkedIn**: [linkedin.com/in/deepak-keshri-89b99213](https://linkedin.com/in/deepak-keshri-89b99213)

## 📄 License

This project is created for portfolio purposes. All rights reserved by Deepak Keshri.

## 🤝 Contributing

This is a personal portfolio project. However, if you find bugs or have suggestions for improvements, feel free to open an issue or submit a pull request.

## 📞 Support

If you have any questions about this portfolio project, please reach out:
- Email: deepakkeshri263@gmail.com
- LinkedIn: [Deepak Keshri](https://linkedin.com/in/deepak-keshri-89b99213)

---

**Built with ❤️ by Deepak Keshri using React + FastAPI**