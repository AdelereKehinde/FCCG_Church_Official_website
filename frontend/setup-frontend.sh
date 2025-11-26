#!/bin/bash
echo "🚀 Setting up Fear of God Church Frontend..."

# Install all dependencies
echo "📦 Installing dependencies..."
npm install vue@next @vue/compat-api vue-router@4 pinia axios @stripe/stripe-js sass css-loader style-loader date-fns

# Optional dependencies
echo "📦 Installing optional dependencies..."
npm install vee-validate @vee-validate/rules vue-toastification

# Development dependencies
echo "🔧 Installing dev dependencies..."
npm install --save-dev @vitejs/plugin-vue vite vue-loader

echo "✅ Frontend setup complete!"
echo "🎉 Run 'npm run dev' to start development server"