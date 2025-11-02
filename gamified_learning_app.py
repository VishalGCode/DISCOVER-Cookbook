"""
Gamified Learning Platform - Main Flask Application
A modern, responsive web application for gamified education
"""

from flask import Flask, render_template, jsonify, request
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'gamified-learning-secret-key-2024'

# Import mock data modules
from data import news_data, quiz_data, badge_data

# ============================================
# ROUTES - Main Application Pages
# ============================================

@app.route('/')
def intro():
    """Landing page with animated intro"""
    return render_template('intro.html')

@app.route('/dashboard')
def dashboard():
    """Main dashboard with news feed and category cards"""
    news = news_data.get_gaming_news()
    leaderboard = news_data.get_leaderboard()
    return render_template('dashboard.html', news=news, leaderboard=leaderboard)

@app.route('/section/<category>')
def section(category):
    """Section page for each category (Kids, Women, Men, Health, Resources)"""
    # Validate category
    valid_categories = ['kids', 'women', 'men', 'health', 'resources']
    if category.lower() not in valid_categories:
        return "Invalid category", 404
    
    # Get category-specific data
    videos = quiz_data.get_videos_for_category(category)
    quizzes = quiz_data.get_quizzes_for_category(category)
    badges = badge_data.get_badges_for_category(category)
    
    return render_template('section.html', 
                         category=category.capitalize(),
                         videos=videos,
                         quizzes=quizzes,
                         badges=badges)

# ============================================
# API ROUTES - For Dynamic Content
# ============================================

@app.route('/api/news')
def api_news():
    """API endpoint to fetch latest gaming news"""
    news = news_data.get_gaming_news()
    return jsonify(news)

@app.route('/api/quiz/<category>')
def api_quiz(category):
    """API endpoint to fetch quiz questions for a category"""
    quizzes = quiz_data.get_quizzes_for_category(category)
    return jsonify(quizzes)

@app.route('/api/submit-quiz', methods=['POST'])
def api_submit_quiz():
    """API endpoint to submit quiz answers and get results"""
    data = request.json
    category = data.get('category')
    answers = data.get('answers', {})
    
    # Calculate score
    correct_answers = quiz_data.get_correct_answers(category)
    score = 0
    total = len(correct_answers)
    
    for question_id, user_answer in answers.items():
        if correct_answers.get(question_id) == user_answer:
            score += 1
    
    # Award badge if score is high enough
    badge_earned = None
    if score >= total * 0.8:  # 80% or higher
        badge_earned = badge_data.award_badge(category, score, total)
    
    return jsonify({
        'score': score,
        'total': total,
        'percentage': round((score / total) * 100, 2),
        'badge': badge_earned
    })

@app.route('/api/badges/<category>')
def api_badges(category):
    """API endpoint to fetch badges for a category"""
    badges = badge_data.get_badges_for_category(category)
    return jsonify(badges)

# ============================================
# ERROR HANDLERS
# ============================================

@app.errorhandler(404)
def not_found(error):
    """Custom 404 error page"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """Custom 500 error page"""
    return render_template('500.html'), 500

# ============================================
# MAIN ENTRY POINT
# ============================================

if __name__ == '__main__':
    # Create necessary directories if they don't exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static/css', exist_ok=True)
    os.makedirs('static/js', exist_ok=True)
    os.makedirs('data', exist_ok=True)
    
    # Run the application
    # Note: Debug mode should be False in production
    app.run(debug=True, host='0.0.0.0', port=5000)
