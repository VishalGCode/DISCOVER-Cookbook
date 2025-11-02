"""
Mock Quiz Data
Provides quiz questions and educational videos for each category
"""

def get_videos_for_category(category):
    """
    Returns educational video links for each category
    Videos are embedded YouTube links from educational channels
    """
    videos = {
        'kids': [
            {
                'title': 'Fun Science Experiments for Kids',
                'url': 'https://www.youtube.com/embed/dQw4w9WgXcQ',
                'description': 'Learn basic science concepts through fun experiments',
                'duration': '10:25'
            },
            {
                'title': 'Math Made Easy - Addition & Subtraction',
                'url': 'https://www.youtube.com/embed/dQw4w9WgXcQ',
                'description': 'Master basic math operations with visual examples',
                'duration': '8:15'
            },
            {
                'title': 'General Knowledge for Young Learners',
                'url': 'https://www.youtube.com/embed/dQw4w9WgXcQ',
                'description': 'Explore the world around us with interesting facts',
                'duration': '12:30'
            }
        ],
        'women': [
            {
                'title': 'Women in STEM - Inspiring Stories',
                'url': 'https://www.youtube.com/embed/dQw4w9WgXcQ',
                'description': 'Learn about pioneering women in science and technology',
                'duration': '15:40'
            },
            {
                'title': 'Financial Literacy for Women',
                'url': 'https://www.youtube.com/embed/dQw4w9WgXcQ',
                'description': 'Essential financial planning and investment strategies',
                'duration': '18:20'
            },
            {
                'title': 'Leadership Skills Development',
                'url': 'https://www.youtube.com/embed/dQw4w9WgXcQ',
                'description': 'Build confidence and leadership capabilities',
                'duration': '14:55'
            }
        ],
        'men': [
            {
                'title': 'Career Development Strategies',
                'url': 'https://www.youtube.com/embed/dQw4w9WgXcQ',
                'description': 'Advance your career with proven strategies',
                'duration': '16:30'
            },
            {
                'title': 'Technology Skills for Modern Workplace',
                'url': 'https://www.youtube.com/embed/dQw4w9WgXcQ',
                'description': 'Essential tech skills for professional growth',
                'duration': '20:15'
            },
            {
                'title': 'Communication & Networking',
                'url': 'https://www.youtube.com/embed/dQw4w9WgXcQ',
                'description': 'Master effective communication in professional settings',
                'duration': '13:45'
            }
        ],
        'health': [
            {
                'title': 'Nutrition Basics - Healthy Eating Guide',
                'url': 'https://www.youtube.com/embed/dQw4w9WgXcQ',
                'description': 'Learn about balanced diet and nutrition essentials',
                'duration': '17:20'
            },
            {
                'title': 'Exercise & Fitness Fundamentals',
                'url': 'https://www.youtube.com/embed/dQw4w9WgXcQ',
                'description': 'Start your fitness journey with proper techniques',
                'duration': '19:10'
            },
            {
                'title': 'Mental Health & Wellness',
                'url': 'https://www.youtube.com/embed/dQw4w9WgXcQ',
                'description': 'Understanding and maintaining mental well-being',
                'duration': '15:30'
            }
        ],
        'resources': [
            {
                'title': 'Study Skills & Time Management',
                'url': 'https://www.youtube.com/embed/dQw4w9WgXcQ',
                'description': 'Effective learning strategies and time management',
                'duration': '14:25'
            },
            {
                'title': 'Digital Literacy Essentials',
                'url': 'https://www.youtube.com/embed/dQw4w9WgXcQ',
                'description': 'Navigate the digital world safely and effectively',
                'duration': '16:40'
            },
            {
                'title': 'Research & Information Skills',
                'url': 'https://www.youtube.com/embed/dQw4w9WgXcQ',
                'description': 'Find and evaluate reliable information sources',
                'duration': '12:50'
            }
        ]
    }
    
    return videos.get(category.lower(), [])

def get_quizzes_for_category(category):
    """
    Returns quiz questions for each category
    Each quiz has multiple-choice questions with correct answers
    """
    quizzes = {
        'kids': [
            {
                'id': 'kids_q1',
                'question': 'What is the largest planet in our solar system?',
                'options': ['Earth', 'Jupiter', 'Mars', 'Saturn'],
                'correct': 1,
                'explanation': 'Jupiter is the largest planet in our solar system!'
            },
            {
                'id': 'kids_q2',
                'question': 'How many sides does a triangle have?',
                'options': ['2', '3', '4', '5'],
                'correct': 1,
                'explanation': 'A triangle has 3 sides and 3 angles.'
            },
            {
                'id': 'kids_q3',
                'question': 'What color do you get when you mix blue and yellow?',
                'options': ['Red', 'Green', 'Purple', 'Orange'],
                'correct': 1,
                'explanation': 'Blue + Yellow = Green!'
            },
            {
                'id': 'kids_q4',
                'question': 'Which animal is known as the "King of the Jungle"?',
                'options': ['Tiger', 'Elephant', 'Lion', 'Bear'],
                'correct': 2,
                'explanation': 'The lion is called the King of the Jungle!'
            },
            {
                'id': 'kids_q5',
                'question': 'How many days are there in a week?',
                'options': ['5', '6', '7', '8'],
                'correct': 2,
                'explanation': 'There are 7 days in a week!'
            }
        ],
        'women': [
            {
                'id': 'women_q1',
                'question': 'Who was the first woman to win a Nobel Prize?',
                'options': ['Marie Curie', 'Mother Teresa', 'Malala Yousafzai', 'Jane Goodall'],
                'correct': 0,
                'explanation': 'Marie Curie won the Nobel Prize in Physics in 1903!'
            },
            {
                'id': 'women_q2',
                'question': 'What percentage of women should be in leadership roles for gender balance?',
                'options': ['30%', '40%', '50%', '60%'],
                'correct': 2,
                'explanation': 'Equal representation means 50% women in leadership!'
            },
            {
                'id': 'women_q3',
                'question': 'Which skill is most important for career advancement?',
                'options': ['Technical skills', 'Communication', 'Both equally', 'Neither'],
                'correct': 2,
                'explanation': 'Both technical and communication skills are crucial!'
            },
            {
                'id': 'women_q4',
                'question': 'What is the gender pay gap in many countries?',
                'options': ['5-10%', '15-20%', '25-30%', '35-40%'],
                'correct': 1,
                'explanation': 'The gender pay gap is typically 15-20% in many countries.'
            },
            {
                'id': 'women_q5',
                'question': 'Who was the first woman to fly solo across the Atlantic?',
                'options': ['Amelia Earhart', 'Sally Ride', 'Valentina Tereshkova', 'Bessie Coleman'],
                'correct': 0,
                'explanation': 'Amelia Earhart achieved this feat in 1932!'
            }
        ],
        'men': [
            {
                'id': 'men_q1',
                'question': 'What is the most important factor in career success?',
                'options': ['Luck', 'Hard work', 'Networking', 'All of the above'],
                'correct': 3,
                'explanation': 'Success requires a combination of all these factors!'
            },
            {
                'id': 'men_q2',
                'question': 'Which programming language is most in-demand in 2024?',
                'options': ['Python', 'Java', 'JavaScript', 'All are valuable'],
                'correct': 3,
                'explanation': 'All major programming languages have strong demand!'
            },
            {
                'id': 'men_q3',
                'question': 'What is the recommended work-life balance ratio?',
                'options': ['80-20', '70-30', '60-40', '50-50'],
                'correct': 2,
                'explanation': 'A 60-40 work-life balance is generally recommended!'
            },
            {
                'id': 'men_q4',
                'question': 'How often should you update your professional skills?',
                'options': ['Yearly', 'Every 2 years', 'Continuously', 'Every 5 years'],
                'correct': 2,
                'explanation': 'Continuous learning is essential in today\'s fast-paced world!'
            },
            {
                'id': 'men_q5',
                'question': 'What is the key to effective leadership?',
                'options': ['Authority', 'Empathy', 'Knowledge', 'All combined'],
                'correct': 3,
                'explanation': 'Great leaders combine authority, empathy, and knowledge!'
            }
        ],
        'health': [
            {
                'id': 'health_q1',
                'question': 'How many hours of sleep do adults need per night?',
                'options': ['4-5 hours', '6-7 hours', '7-9 hours', '10-12 hours'],
                'correct': 2,
                'explanation': 'Adults need 7-9 hours of sleep for optimal health!'
            },
            {
                'id': 'health_q2',
                'question': 'How much water should you drink daily?',
                'options': ['2 liters', '4 liters', '6 liters', '8 liters'],
                'correct': 0,
                'explanation': 'About 2 liters (8 glasses) of water per day is recommended!'
            },
            {
                'id': 'health_q3',
                'question': 'How many minutes of exercise per week is recommended?',
                'options': ['75 minutes', '150 minutes', '300 minutes', '500 minutes'],
                'correct': 1,
                'explanation': '150 minutes of moderate exercise per week is ideal!'
            },
            {
                'id': 'health_q4',
                'question': 'What percentage of your plate should be vegetables?',
                'options': ['25%', '33%', '50%', '75%'],
                'correct': 2,
                'explanation': 'Half your plate should be filled with vegetables!'
            },
            {
                'id': 'health_q5',
                'question': 'How often should you take breaks during work?',
                'options': ['Every hour', 'Every 2 hours', 'Every 4 hours', 'Once a day'],
                'correct': 0,
                'explanation': 'Taking breaks every hour helps maintain focus and health!'
            }
        ],
        'resources': [
            {
                'id': 'resources_q1',
                'question': 'What is the Pomodoro Technique?',
                'options': ['Cooking method', 'Time management', 'Exercise routine', 'Study technique'],
                'correct': 1,
                'explanation': 'The Pomodoro Technique is a time management method!'
            },
            {
                'id': 'resources_q2',
                'question': 'Which is the most reliable source for research?',
                'options': ['Social media', 'Peer-reviewed journals', 'Blogs', 'Forums'],
                'correct': 1,
                'explanation': 'Peer-reviewed journals provide the most reliable information!'
            },
            {
                'id': 'resources_q3',
                'question': 'What does SMART stand for in goal setting?',
                'options': ['Simple, Measurable, Achievable, Realistic, Timely',
                          'Specific, Measurable, Achievable, Relevant, Time-bound',
                          'Strategic, Meaningful, Actionable, Realistic, Trackable',
                          'Systematic, Manageable, Attainable, Reasonable, Targeted'],
                'correct': 1,
                'explanation': 'SMART: Specific, Measurable, Achievable, Relevant, Time-bound!'
            },
            {
                'id': 'resources_q4',
                'question': 'What is digital literacy?',
                'options': ['Reading ebooks', 'Using social media', 'Understanding and using digital tools effectively', 'Typing fast'],
                'correct': 2,
                'explanation': 'Digital literacy is about effectively using digital tools and information!'
            },
            {
                'id': 'resources_q5',
                'question': 'How can you identify fake news?',
                'options': ['Check the source', 'Verify with multiple sources', 'Look for bias', 'All of the above'],
                'correct': 3,
                'explanation': 'Use all these methods to identify fake news!'
            }
        ]
    }
    
    return quizzes.get(category.lower(), [])

def get_correct_answers(category):
    """
    Returns a dictionary of correct answers for quiz validation
    """
    quizzes = get_quizzes_for_category(category)
    correct_answers = {}
    
    for quiz in quizzes:
        correct_answers[quiz['id']] = quiz['correct']
    
    return correct_answers
