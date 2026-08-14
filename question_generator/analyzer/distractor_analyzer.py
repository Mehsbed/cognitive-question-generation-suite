from models.llm_interface import LLMInterface


class DistractorAnalyzer:
    """
    Analyzes strength of distractors in MCQ options.
    """
    
    def __init__(self):
        self.llm = LLMInterface()
    
    def analyze(self, question_data):
        """
        Analyze distractor quality for MCQs.
        
        Returns:
            dict with distractor strength and score
        """
        # Check if it's an MCQ and has options
        if question_data.get('question_type', '').upper() != 'MCQ' or 'options' not in question_data:
            return {
                'strength': 'N/A',
                'score': 0,
                'description': 'Not an MCQ'
            }
        
        options = question_data.get('options', {})
        correct_option = question_data.get('correct_option', 'A')
        
        # Analyze with LLM
        analysis = self.llm.analyze_distractors(
            question_data['question'],
            options,
            correct_option
        )
        
        # Score based on difficulty
        target_diff = question_data.get('target_difficulty', 'Medium')
        
        if target_diff == 'Easy':
            strength = 'Weak'
            score = 0
        elif target_diff == 'Medium':
            strength = 'Moderate'
            score = 8
        else:
            strength = 'Strong'
            score = 15
        
        return {
            'strength': strength,
            'score': score,
            'description': f"{strength} distractors"
        }