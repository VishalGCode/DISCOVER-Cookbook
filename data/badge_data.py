"""
Mock Badge Data
Provides badge definitions and award logic for achievements
"""

from datetime import datetime

def get_badges_for_category(category):
    """
    Returns available badges for each category
    Each badge has: name, description, icon, requirement, rarity
    """
    badges = {
        'kids': [
            {
                'id': 'kids_bronze',
                'name': 'Young Explorer',
                'description': 'Complete your first quiz!',
                'icon': '🌟',
                'requirement': 'Score 60% or higher',
                'rarity': 'Common',
                'color': '#CD7F32'
            },
            {
                'id': 'kids_silver',
                'name': 'Smart Student',
                'description': 'Score 80% or higher on a quiz',
                'icon': '⭐',
                'requirement': 'Score 80% or higher',
                'rarity': 'Uncommon',
                'color': '#C0C0C0'
            },
            {
                'id': 'kids_gold',
                'name': 'Science Star',
                'description': 'Perfect score on a science quiz!',
                'icon': '🌟',
                'requirement': 'Score 100%',
                'rarity': 'Rare',
                'color': '#FFD700'
            },
            {
                'id': 'kids_platinum',
                'name': 'Math Master',
                'description': 'Complete all math quizzes perfectly',
                'icon': '💎',
                'requirement': 'Perfect scores on all quizzes',
                'rarity': 'Epic',
                'color': '#E5E4E2'
            }
        ],
        'women': [
            {
                'id': 'women_bronze',
                'name': 'Empowered Learner',
                'description': 'Start your learning journey',
                'icon': '💪',
                'requirement': 'Score 60% or higher',
                'rarity': 'Common',
                'color': '#CD7F32'
            },
            {
                'id': 'women_silver',
                'name': 'Rising Leader',
                'description': 'Show leadership potential',
                'icon': '👑',
                'requirement': 'Score 80% or higher',
                'rarity': 'Uncommon',
                'color': '#C0C0C0'
            },
            {
                'id': 'women_gold',
                'name': 'STEM Champion',
                'description': 'Excel in STEM topics',
                'icon': '🔬',
                'requirement': 'Score 100%',
                'rarity': 'Rare',
                'color': '#FFD700'
            },
            {
                'id': 'women_platinum',
                'name': 'Trailblazer',
                'description': 'Master all women empowerment topics',
                'icon': '🚀',
                'requirement': 'Perfect scores on all quizzes',
                'rarity': 'Epic',
                'color': '#E5E4E2'
            }
        ],
        'men': [
            {
                'id': 'men_bronze',
                'name': 'Career Starter',
                'description': 'Begin your professional journey',
                'icon': '💼',
                'requirement': 'Score 60% or higher',
                'rarity': 'Common',
                'color': '#CD7F32'
            },
            {
                'id': 'men_silver',
                'name': 'Tech Enthusiast',
                'description': 'Show technical aptitude',
                'icon': '💻',
                'requirement': 'Score 80% or higher',
                'rarity': 'Uncommon',
                'color': '#C0C0C0'
            },
            {
                'id': 'men_gold',
                'name': 'Professional Expert',
                'description': 'Demonstrate professional excellence',
                'icon': '🎯',
                'requirement': 'Score 100%',
                'rarity': 'Rare',
                'color': '#FFD700'
            },
            {
                'id': 'men_platinum',
                'name': 'Industry Leader',
                'description': 'Master all professional skills',
                'icon': '🏆',
                'requirement': 'Perfect scores on all quizzes',
                'rarity': 'Epic',
                'color': '#E5E4E2'
            }
        ],
        'health': [
            {
                'id': 'health_bronze',
                'name': 'Health Aware',
                'description': 'Start your wellness journey',
                'icon': '🍎',
                'requirement': 'Score 60% or higher',
                'rarity': 'Common',
                'color': '#CD7F32'
            },
            {
                'id': 'health_silver',
                'name': 'Fitness Enthusiast',
                'description': 'Show commitment to health',
                'icon': '🏃',
                'requirement': 'Score 80% or higher',
                'rarity': 'Uncommon',
                'color': '#C0C0C0'
            },
            {
                'id': 'health_gold',
                'name': 'Wellness Warrior',
                'description': 'Excel in health knowledge',
                'icon': '💪',
                'requirement': 'Score 100%',
                'rarity': 'Rare',
                'color': '#FFD700'
            },
            {
                'id': 'health_platinum',
                'name': 'Health Hero',
                'description': 'Master all health topics',
                'icon': '🦸',
                'requirement': 'Perfect scores on all quizzes',
                'rarity': 'Epic',
                'color': '#E5E4E2'
            }
        ],
        'resources': [
            {
                'id': 'resources_bronze',
                'name': 'Knowledge Seeker',
                'description': 'Begin exploring resources',
                'icon': '📚',
                'requirement': 'Score 60% or higher',
                'rarity': 'Common',
                'color': '#CD7F32'
            },
            {
                'id': 'resources_silver',
                'name': 'Research Pro',
                'description': 'Show research skills',
                'icon': '🔍',
                'requirement': 'Score 80% or higher',
                'rarity': 'Uncommon',
                'color': '#C0C0C0'
            },
            {
                'id': 'resources_gold',
                'name': 'Information Master',
                'description': 'Excel in digital literacy',
                'icon': '🎓',
                'requirement': 'Score 100%',
                'rarity': 'Rare',
                'color': '#FFD700'
            },
            {
                'id': 'resources_platinum',
                'name': 'Learning Legend',
                'description': 'Master all learning resources',
                'icon': '🌟',
                'requirement': 'Perfect scores on all quizzes',
                'rarity': 'Epic',
                'color': '#E5E4E2'
            }
        ]
    }
    
    return badges.get(category.lower(), [])

def award_badge(category, score, total):
    """
    Awards a badge based on quiz performance
    Returns the badge object if earned, None otherwise
    """
    percentage = (score / total) * 100
    badges = get_badges_for_category(category)
    
    # Determine which badge to award based on score
    if percentage == 100:
        badge = badges[2] if len(badges) > 2 else badges[-1]  # Gold badge
    elif percentage >= 80:
        badge = badges[1] if len(badges) > 1 else badges[0]  # Silver badge
    elif percentage >= 60:
        badge = badges[0]  # Bronze badge
    else:
        return None
    
    # Add timestamp to badge
    badge['earned_at'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    badge['score'] = f"{score}/{total}"
    badge['percentage'] = round(percentage, 2)
    
    return badge

def get_user_badges(user_id=None):
    """
    Returns all badges earned by a user
    For demo purposes, returns sample earned badges
    """
    sample_badges = [
        {
            'id': 'kids_silver',
            'name': 'Smart Student',
            'icon': '⭐',
            'category': 'Kids',
            'earned_at': '2024-10-15 14:30:00'
        },
        {
            'id': 'health_bronze',
            'name': 'Health Aware',
            'icon': '🍎',
            'category': 'Health',
            'earned_at': '2024-10-20 09:15:00'
        },
        {
            'id': 'resources_gold',
            'name': 'Information Master',
            'icon': '🎓',
            'category': 'Resources',
            'earned_at': '2024-10-28 16:45:00'
        }
    ]
    
    return sample_badges

def get_badge_statistics():
    """
    Returns statistics about badges
    """
    stats = {
        'total_badges': 20,
        'earned_badges': 3,
        'completion_rate': 15.0,
        'rarest_badge': {
            'name': 'Learning Legend',
            'rarity': 'Epic',
            'icon': '🌟'
        }
    }
    
    return stats
