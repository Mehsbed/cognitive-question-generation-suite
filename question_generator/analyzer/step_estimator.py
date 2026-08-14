from models.llm_interface import LLMInterface


class StepEstimator:
    """
    Estimates number of reasoning steps required to solve the question.
    Uses LLM to simulate solving process.
    """
    
    def __init__(self):
        self.llm = LLMInterface()
    
    def estimate_steps(self, question_data):
        """
        Estimate reasoning steps needed.
        
        Returns:
            dict with step count and score
        """
        # Get LLM reasoning trace (simulated)
        reasoning = self.llm.get_reasoning_trace(question_data['question'])
        
        # Count steps from reasoning
        step_count = reasoning.count('Step')
        
        # Fallback: use target difficulty
        if step_count == 0:
            target_diff = question_data.get('target_difficulty', 'Medium')
            if target_diff == 'Easy':
                step_count = 2
            elif target_diff == 'Medium':
                step_count = 3
            else:
                step_count = 5
        
        # Scoring
        if step_count <= 1:
            score = 5
        elif step_count <= 3:
            score = 14
        else:
            score = 20
        
        return {
            'step_count': step_count,
            'score': score,
            'description': f"{step_count} reasoning steps"
        }
