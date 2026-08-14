import random
from syllabus.syllabus_graph import SyllabusGraph
from models.llm_interface import LLMInterface


class QuestionGenerator:
    """
    Core question generation engine using LLM.
    """
    
    def __init__(self):
        self.syllabus = SyllabusGraph()
        self.llm = LLMInterface()
    
    def generate_question(self, class_level, subject, topic, target_difficulty, question_type="MCQ"):
        """
        Generate a SINGLE question using LLM.
        
        Args:
            class_level: Educational level (9-12)
            subject: Subject area (Physics, Mathematics)
            topic: Specific topic within subject
            target_difficulty: Intended difficulty (Easy/Medium/Hard)
            question_type: MCQ or SUBJECTIVE
        
        Returns:
            Dictionary containing question data
        """
        # Normalize inputs
        question_type = question_type.upper()
        target_difficulty = target_difficulty.title()
        
        print(f"[INFO] Generating {question_type} question: {subject} - {topic} ({target_difficulty})")
        
        # Get topic metadata from syllabus
        topic_info = self.syllabus.get_topic_info(subject, topic, class_level)
        
        # Generate question using LLM
        llm_result = self.llm.generate_question(
            subject=subject,
            topic=topic,
            class_level=class_level,
            difficulty=target_difficulty,
            question_type=question_type
        )
        
        if not llm_result or 'question' not in llm_result:
            print("[WARNING] LLM generation failed, using fallback template...")
            return self._generate_fallback_question(
                class_level, subject, topic, target_difficulty, question_type
            )
        
        # Prepare question data
        question_data = {
            'question': llm_result['question'],
            'class_level': class_level,
            'subject': subject,
            'topic': topic,
            'target_difficulty': target_difficulty,
            'question_type': question_type
        }
        
        # Add MCQ-specific data
        if question_type == "MCQ":
            if all(key in llm_result for key in ['option_A', 'option_B', 'option_C', 'option_D']):
                question_data['options'] = {
                    'A': llm_result['option_A'],
                    'B': llm_result['option_B'],
                    'C': llm_result['option_C'],
                    'D': llm_result['option_D']
                }
                question_data['correct_option'] = llm_result.get('correct_option', 'A')
                question_data['correct_answer'] = llm_result.get('answer', question_data['options'][question_data['correct_option']])
            else:
                print("[WARNING] Incomplete MCQ data, using fallback...")
                return self._generate_fallback_question(
                    class_level, subject, topic, target_difficulty, question_type
                )
        else:  # SUBJECTIVE
            question_data['correct_answer'] = llm_result.get('answer', 'Answer not provided')
        
        print(f"[SUCCESS] Question generated successfully!\n")
        return question_data
    
    def _generate_fallback_question(self, class_level, subject, topic, target_difficulty, question_type):
        """Fallback to template-based generation if LLM fails."""
        templates = self._get_fallback_templates()
        
        try:
            template = random.choice(templates[subject][topic][target_difficulty])
        except KeyError:
            template = {
                'text': f"[Fallback] Solve this {target_difficulty} level {topic} problem for Class {class_level}.",
                'params': {},
                'correct_answer': "Answer requires manual verification",
                'concepts': [topic],
                'steps': 3
            }
        
        question_text = self._construct_question(template)
        
        question_data = {
            'question': question_text,
            'class_level': class_level,
            'subject': subject,
            'topic': topic,
            'target_difficulty': target_difficulty,
            'question_type': question_type,
            'correct_answer': template['correct_answer']
        }
        
        if question_type == "MCQ":
            from generator.distractor_generator import DistractorGenerator
            distractor_gen = DistractorGenerator()
            options_data = distractor_gen.generate_options(
                question_text, 
                template['correct_answer'],
                target_difficulty
            )
            question_data.update(options_data)
        
        return question_data
    
    def _construct_question(self, template):
        """Construct question text from template."""
        question = template['text']
        for param, value in template.get('params', {}).items():
            question = question.replace(f"{{{param}}}", str(value))
        return question
    
    def _get_fallback_templates(self):
        """Fallback templates if LLM fails."""
        return {
            'Physics': {
                'Kinematics': {
                    'Easy': [{
                        'text': "A car accelerates uniformly from rest at 5 m/s². What is its velocity after 10 seconds?",
                        'correct_answer': '50 m/s',
                        'concepts': ['Equations of Motion'],
                        'steps': 2
                    }],
                    'Medium': [{
                        'text': "A ball is thrown vertically upward with an initial velocity of 20 m/s. How long will it take to return to the thrower's hand? (g = 10 m/s²)",
                        'correct_answer': '4 seconds',
                        'concepts': ['Projectile Motion'],
                        'steps': 3
                    }],
                    'Hard': [{
                        'text': "A particle moves such that its velocity varies with time as v(t) = 2t² + 3t m/s. If at t = 0, the particle is at position x = 5 m, what is its displacement at t = 4 seconds?",
                        'correct_answer': '72.67 m',
                        'concepts': ['Kinematics', 'Calculus', 'Integration'],
                        'steps': 5
                    }]
                },
                "Newton'S Laws": {
                    'Easy': [{
                        'text': "What net force is required to accelerate a 10 kg object at 2 m/s²?",
                        'correct_answer': '20 N',
                        'concepts': ["Newton's Second Law"],
                        'steps': 1
                    }],
                    'Medium': [{
                        'text': "A block of mass 5 kg rests on a horizontal surface with coefficient of friction μ = 0.4. What minimum horizontal force is needed to move it? (g = 10 m/s²)",
                        'correct_answer': '20 N',
                        'concepts': ['Friction', 'Normal Force'],
                        'steps': 3
                    }],
                    'Hard': [{
                        'text': "Two blocks of masses 3 kg and 5 kg are connected by a string over a frictionless pulley. If released from rest, find the acceleration. (g = 10 m/s²)",
                        'correct_answer': '2.5 m/s²',
                        'concepts': ['Pulley System', 'Free Body Diagrams'],
                        'steps': 5
                    }]
                }
            },
            'Mathematics': {
                'Algebra': {
                    'Easy': [{
                        'text': "Solve for x: 3x + 5 = 20",
                        'correct_answer': 'x = 5',
                        'concepts': ['Linear Equations'],
                        'steps': 2
                    }],
                    'Medium': [{
                        'text': "Solve the quadratic equation: x² - 7x + 12 = 0",
                        'correct_answer': 'x = 3 or x = 4',
                        'concepts': ['Quadratic Equations'],
                        'steps': 3
                    }],
                    'Hard': [{
                        'text': "Find all real solutions to: x⁴ - 13x² + 36 = 0",
                        'correct_answer': 'x = ±2, ±3',
                        'concepts': ['Biquadratic Equations'],
                        'steps': 5
                    }]
                },
                'Calculus': {
                    'Easy': [{
                        'text': "Find the derivative of f(x) = 2x³ + 3x²",
                        'correct_answer': "f'(x) = 6x² + 6x",
                        'concepts': ['Differentiation'],
                        'steps': 2
                    }],
                    'Medium': [{
                        'text': "Find the local maxima and minima of f(x) = x³ - 6x² + 9x - 4",
                        'correct_answer': 'Local max at x=1, local min at x=3',
                        'concepts': ['Maxima/Minima'],
                        'steps': 4
                    }],
                    'Hard': [{
                        'text': "Evaluate: ∫₀¹ (x² + 2x)eˣ dx",
                        'correct_answer': 'e - 1 ≈ 1.718',
                        'concepts': ['Integration by Parts'],
                        'steps': 6
                    }]
                }
            }
        }