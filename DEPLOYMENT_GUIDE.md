# Deployment Guide - Capital City Explorer

## 📋 Table of Contents
1. [Push to GitHub](#push-to-github)
2. [Deploy to Streamlit Cloud (Recommended - Free)](#deploy-to-streamlit-cloud)
3. [Deploy to Heroku](#deploy-to-heroku)
4. [Deploy with Docker](#deploy-with-docker)
5. [Other Platforms](#other-platforms)

---

## 🚀 Push to GitHub

### Step 1: Create a `.gitignore` file
Make sure you don't push unnecessary files to GitHub.

### Step 2: Initialize Git Repository
```powershell
# Navigate to your project directory
cd "E:\Visual Studio Codes\Project Files\Nation-Fact-Explorer"

# Initialize git
git init

# Add all files
git add .

# Create first commit
git commit -m "Initial commit: Capital City Explorer with src folder structure"
```

### Step 3: Create GitHub Repository
1. Go to https://github.com/new
2. Name your repository: `capital-city-explorer` (or any name you prefer)
3. **DO NOT** initialize with README (we already have one)
4. Click "Create repository"

### Step 4: Push to GitHub
```powershell
# Add remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/capital-city-explorer.git

# Push to GitHub
git branch -M main
git push -u origin main
```

---

## ☁️ Deploy to Streamlit Cloud (Recommended - Free)

**Why Streamlit Cloud?**
- ✅ **FREE** for public repositories
- ✅ Easiest deployment for Streamlit apps
- ✅ Auto-deploys on GitHub push
- ✅ Custom subdomain (yourapp.streamlit.app)

### Step 1: Push to GitHub (Complete steps above first)

### Step 2: Sign up for Streamlit Cloud
1. Go to https://streamlit.io/cloud
2. Click "Sign up" and use your GitHub account
3. Authorize Streamlit to access your repositories

### Step 3: Deploy Your App
1. Click "New app" button
2. Select your repository: `YOUR_USERNAME/capital-city-explorer`
3. Set **Main file path**: `src/app.py` ⚠️ **IMPORTANT**
4. Click "Deploy!"

### Step 4: Wait for Deployment
- First deployment takes 2-3 minutes
- You'll get a URL like: `https://YOUR_USERNAME-capital-city-explorer.streamlit.app`

### Step 5: (Optional) Custom Domain
- Click "Settings" → "Custom domain"
- Follow instructions to set up your own domain

**🎉 That's it! Your app is live and will auto-update when you push to GitHub!**

---

## 🔧 Deploy to Heroku

**Cost:** Free tier available (550-1000 dyno hours/month)

### Step 1: Install Heroku CLI
```powershell
# Download from: https://devcenter.heroku.com/articles/heroku-cli
# Or use winget:
winget install Heroku.HerokuCLI
```

### Step 2: Login to Heroku
```powershell
heroku login
```

### Step 3: Create Heroku App
```powershell
# Create app (choose a unique name)
heroku create capital-city-explorer

# Or let Heroku generate a name
heroku create
```

### Step 4: Deploy
```powershell
# Push to Heroku
git push heroku main

# Open your app
heroku open
```

### Step 5: View Logs (if needed)
```powershell
heroku logs --tail
```

**Your app will be live at:** `https://capital-city-explorer.herokuapp.com`

---

## 🐳 Deploy with Docker

**Platforms supporting Docker:** AWS, Google Cloud, Azure, DigitalOcean, etc.

### Step 1: Build Docker Image
```powershell
# Build the image
docker build -t capital-city-explorer .

# Run locally to test
docker run -p 8501:8501 capital-city-explorer
```

### Step 2: Push to Docker Hub (Optional)
```powershell
# Login to Docker Hub
docker login

# Tag your image
docker tag capital-city-explorer YOUR_DOCKERHUB_USERNAME/capital-city-explorer

# Push to Docker Hub
docker push YOUR_DOCKERHUB_USERNAME/capital-city-explorer
```

### Step 3: Deploy to Cloud Platform

#### AWS (Elastic Container Service)
```bash
# Install AWS CLI and configure
aws configure

# Push to ECR and deploy (detailed steps in AWS docs)
```

#### Google Cloud Run
```bash
# Install gcloud CLI
gcloud builds submit --tag gcr.io/PROJECT_ID/capital-city-explorer
gcloud run deploy --image gcr.io/PROJECT_ID/capital-city-explorer --platform managed
```

#### Azure Container Instances
```bash
az container create --resource-group myResourceGroup \
  --name capital-city-explorer \
  --image YOUR_DOCKERHUB_USERNAME/capital-city-explorer \
  --dns-name-label capital-city-explorer \
  --ports 8501
```

---

## 🌐 Other Platforms

### Railway.app (Easy & Free Tier)
1. Go to https://railway.app
2. Sign in with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Select your repository
5. Set start command: `streamlit run src/app.py --server.port=$PORT`
6. Deploy!

### Render.com (Free Tier)
1. Go to https://render.com
2. Click "New +" → "Web Service"
3. Connect your GitHub repository
4. Set:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `streamlit run src/app.py --server.port=$PORT --server.address=0.0.0.0`
5. Deploy!

### Fly.io
```powershell
# Install flyctl
powershell -Command "iwr https://fly.io/install.ps1 -useb | iex"

# Login
flyctl auth login

# Launch app
flyctl launch

# Deploy
flyctl deploy
```

---

## 📝 Important Notes

### Environment Variables
If you need to add API keys or secrets:

**Streamlit Cloud:**
- Go to app settings → "Secrets"
- Add in TOML format:
```toml
API_KEY = "your-secret-key"
```

**Heroku:**
```powershell
heroku config:set API_KEY=your-secret-key
```

**Docker:**
```powershell
docker run -e API_KEY=your-secret-key -p 8501:8501 capital-city-explorer
```

### Custom Requirements
If you add new Python packages:
1. Update `requirements.txt`
2. Commit and push to GitHub
3. Streamlit Cloud will auto-redeploy
4. For Heroku: `git push heroku main`

### Troubleshooting

**App crashes on startup?**
- Check logs: `heroku logs --tail` (Heroku) or view logs in Streamlit Cloud dashboard
- Verify `src/app.py` path is correct
- Ensure all dependencies in `requirements.txt`

**Import errors?**
- Make sure `src/__init__.py` exists (✅ we have it)
- Verify imports use relative paths in `src/app.py` (✅ fixed)

**Port issues?**
- Our `Procfile` uses `$PORT` variable (✅ correct)
- Dockerfile exposes port 8501 (✅ correct)

---

## 🎯 Recommended Deployment Strategy

**For beginners or quick demos:**
→ **Streamlit Cloud** (easiest, free, perfect for Streamlit apps)

**For production with custom domain:**
→ **Railway.app** or **Render.com** (still easy, good free tiers)

**For enterprise/scalability:**
→ **Docker on AWS/GCP/Azure** (most control, most complex)

**For existing Heroku users:**
→ **Heroku** (familiar, good ecosystem)

---

## 🔄 Continuous Deployment

Once set up with Streamlit Cloud or Heroku:

1. Make changes to your code
2. Commit: `git commit -am "Added new feature"`
3. Push: `git push origin main`
4. **Auto-deploys!** ✨

---

## 📞 Need Help?

- **Streamlit Docs:** https://docs.streamlit.io/streamlit-community-cloud/get-started
- **Heroku Docs:** https://devcenter.heroku.com/articles/getting-started-with-python
- **Docker Docs:** https://docs.docker.com/get-started/

---

**Happy Deploying! 🚀**
