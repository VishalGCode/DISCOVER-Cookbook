"""
Mock Gaming News Data
Provides gaming news headlines and leaderboard information
"""

from datetime import datetime, timedelta
import random

def get_gaming_news():
    """
    Returns a list of gaming news articles
    Each article has: title, summary, timestamp, category
    """
    news_items = [
        {
            'id': 1,
            'title': '🎮 New Educational Game Breaks Records',
            'summary': 'MathQuest 2024 reaches 1 million players worldwide, making learning fun and engaging for students of all ages.',
            'timestamp': (datetime.now() - timedelta(hours=2)).strftime('%Y-%m-%d %H:%M'),
            'category': 'Education',
            'icon': '🏆'
        },
        {
            'id': 2,
            'title': '🧠 Brain Training Games Boost Cognitive Skills',
            'summary': 'Recent studies show that gamified learning improves memory retention by 40% compared to traditional methods.',
            'timestamp': (datetime.now() - timedelta(hours=5)).strftime('%Y-%m-%d %H:%M'),
            'category': 'Research',
            'icon': '🔬'
        },
        {
            'id': 3,
            'title': '🌟 Top 10 Learning Platforms of 2024',
            'summary': 'Gamified Learning Platform ranks #1 for user engagement and educational impact in the latest industry report.',
            'timestamp': (datetime.now() - timedelta(hours=8)).strftime('%Y-%m-%d %H:%M'),
            'category': 'Rankings',
            'icon': '📊'
        },
        {
            'id': 4,
            'title': '👨‍👩‍👧‍👦 Family Learning Night Success',
            'summary': 'Over 50,000 families participated in the global learning challenge, completing quizzes together and earning badges.',
            'timestamp': (datetime.now() - timedelta(hours=12)).strftime('%Y-%m-%d %H:%M'),
            'category': 'Community',
            'icon': '🎉'
        },
        {
            'id': 5,
            'title': '🚀 New Science Module Launched',
            'summary': 'Explore the universe with our new Space Science module featuring interactive quizzes and video lessons.',
            'timestamp': (datetime.now() - timedelta(hours=18)).strftime('%Y-%m-%d %H:%M'),
            'category': 'Updates',
            'icon': '🌌'
        },
        {
            'id': 6,
            'title': '💡 AI-Powered Learning Assistant Released',
            'summary': 'Our new AI tutor helps personalize learning paths based on individual progress and learning styles.',
            'timestamp': (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d %H:%M'),
            'category': 'Technology',
            'icon': '🤖'
        },
        {
            'id': 7,
            'title': '🏅 Monthly Challenge Winners Announced',
            'summary': 'Congratulations to all participants! Top scorers receive exclusive badges and special recognition.',
            'timestamp': (datetime.now() - timedelta(days=1, hours=6)).strftime('%Y-%m-%d %H:%M'),
            'category': 'Events',
            'icon': '🎖️'
        },
        {
            'id': 8,
            'title': '📚 New Health & Wellness Content Added',
            'summary': 'Learn about nutrition, exercise, and mental health through engaging quizzes and expert video content.',
            'timestamp': (datetime.now() - timedelta(days=2)).strftime('%Y-%m-%d %H:%M'),
            'category': 'Health',
            'icon': '💪'
        }
    ]
    
    return news_items

def get_leaderboard():
    """
    Returns top learners leaderboard
    Each entry has: rank, username, score, badges, level
    """
    leaderboard = [
        {
            'rank': 1,
            'username': 'BrainMaster_2024',
            'score': 9850,
            'badges': 47,
            'level': 25,
            'avatar': '🧙‍♂️'
        },
        {
            'rank': 2,
            'username': 'QuizQueen_Pro',
            'score': 9720,
            'badges': 45,
            'level': 24,
            'avatar': '👑'
        },
        {
            'rank': 3,
            'username': 'ScienceNinja',
            'score': 9580,
            'badges': 43,
            'level': 23,
            'avatar': '🥷'
        },
        {
            'rank': 4,
            'username': 'MathWizard_99',
            'score': 9420,
            'badges': 41,
            'level': 22,
            'avatar': '🧙‍♀️'
        },
        {
            'rank': 5,
            'username': 'HealthHero',
            'score': 9280,
            'badges': 40,
            'level': 21,
            'avatar': '🦸'
        },
        {
            'rank': 6,
            'username': 'KnowledgeKnight',
            'score': 9150,
            'badges': 38,
            'level': 20,
            'avatar': '⚔️'
        },
        {
            'rank': 7,
            'username': 'LearningLegend',
            'score': 9020,
            'badges': 37,
            'level': 19,
            'avatar': '🌟'
        },
        {
            'rank': 8,
            'username': 'SmartScholar',
            'score': 8890,
            'badges': 35,
            'level': 18,
            'avatar': '📖'
        }
    ]
    
    return leaderboard

def get_announcements():
    """
    Returns platform announcements
    """
    announcements = [
        {
            'title': '🎊 Weekend Challenge',
            'message': 'Double points on all quizzes this weekend!',
            'type': 'event'
        },
        {
            'title': '🔔 New Features',
            'message': 'Check out our new badge collection system!',
            'type': 'update'
        },
        {
            'title': '⚡ Maintenance Notice',
            'message': 'Scheduled maintenance on Sunday 2AM-4AM UTC',
            'type': 'info'
        }
    ]
    
    return announcements
