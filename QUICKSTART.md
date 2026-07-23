# Music Mania - Quick Start Guide

## 🚀 Easy Deployment with One Script

### Windows Users
```bash
double-click musicmain.bat
OR
musicmain.bat
```

### Linux/macOS Users
```bash
chmod +x musicmain.sh
./musicmain.sh
OR
bash musicmain.sh
```

### All Platforms - Python Script
```bash
python musicmain.py
OR
python3 musicmain.py
```

---

## 📋 What the Script Does

✅ Checks Python version (3.8+)
✅ Checks Node.js installation
✅ Creates Python virtual environment
✅ Installs backend dependencies
✅ Installs frontend dependencies
✅ Creates .env files from templates
✅ Starts backend on port 8000
✅ Starts frontend on port 3000
✅ Displays all access URLs

---

## 🔗 Access Your Application

**After running the script, open these URLs:**

- 🏠 **Home Page**: http://localhost:3000
- 🎵 **Music Search**: http://localhost:3000/search
- 🔑 **Admin Panel**: http://localhost:3000/admin
  - Username: `admin`
  - Password: `admin123`
- 📚 **API Docs**: http://localhost:8000/docs
- 📖 **ReDoc**: http://localhost:8000/redoc

---

## 💬 Community & Support

- 📢 **Main Channel**: https://t.me/renderflowofcbothub
- 📖 **User Guide**: https://t.me/+SPCfo4sKm7NmYzE1
- 🆘 **Support**: https://t.me/renderflowsupportofficialbot

---

## 🛑 Stopping the Application

Press `Ctrl + C` in the terminal to stop all services

---

## ⚙️ Manual Setup (If Script Fails)

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python main.py
```

### Frontend (New Terminal)
```bash
cd frontend
npm install
cp .env.example .env
npm start
```

---

## 🐛 Troubleshooting

### Port 3000 or 8000 already in use?
- Kill existing processes or use different ports
- Edit `.env` files to change ports

### Dependencies not installing?
- Delete `venv` and `node_modules` folders
- Run the script again

### Python/Node not found?
- Install Python 3.8+ from https://python.org
- Install Node.js from https://nodejs.org
- Restart your terminal

---

**Made with ❤️ by devilxcoderandencoder**
