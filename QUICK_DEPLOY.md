# Quick Start: Push to GitHub and Deploy

## Step 1: Initialize Git and Commit
# Copy and run these commands one by one:

# Initialize git repository
git init

# Add all files
git add .

# Create first commit
git commit -m "Initial commit: Capital City Explorer with organized src/ structure"

## Step 2: Create GitHub Repository
# 1. Go to: https://github.com/new
# 2. Repository name: capital-city-explorer (or your choice)
# 3. Description: "A Streamlit app to explore country capitals, flags, population, and fun facts using DBpedia"
# 4. Choose Public or Private
# 5. DO NOT initialize with README (we already have one)
# 6. Click "Create repository"

## Step 3: Push to GitHub
# Replace YOUR_USERNAME with your actual GitHub username:

git remote add origin https://github.com/YOUR_USERNAME/capital-city-explorer.git
git branch -M main
git push -u origin main

# ✅ Your code is now on GitHub!

## Step 4: Deploy to Streamlit Cloud (FREE & EASY)

# 1. Go to: https://streamlit.io/cloud
# 2. Click "Sign up" / "Sign in" with your GitHub account
# 3. Click "New app"
# 4. Select your repository: YOUR_USERNAME/capital-city-explorer
# 5. Main file path: src/app.py  ⚠️ IMPORTANT!
# 6. Click "Deploy!"

# 🎉 Your app will be live at: https://YOUR_USERNAME-capital-city-explorer.streamlit.app

## Future Updates

# After making changes:
git add .
git commit -m "Describe your changes here"
git push

# Streamlit Cloud will automatically redeploy! ✨
