import random


class DistractorGenerator:
    """
    Generates plausible distractors (wrong options) for MCQ questions.
    Based on common student misconceptions and errors.
    """
    
    def generate_options(self, question, correct_answer, difficulty):
        """
        Generate MCQ options with plausible distractors.
        
        Args:
            question: Question text
            correct_answer: The correct answer value
            difficulty: Easy/Medium/Hard (affects distractor sophistication)
        
        Returns:
            Dictionary with options and correct option key
        """
        # Convert correct answer to numeric if possible
        try:
            correct_num = float(correct_answer)
            distractors = self._generate_numeric_distractors(correct_num, difficulty)
        except (ValueError, TypeError):
            distractors = self._generate_conceptual_distractors(correct_answer, difficulty)
        
        # Create options dictionary
        all_options = [correct_answer] + distractors[:3]  # Limit to 4 options
        random.shuffle(all_options)
        
        options = {chr(65 + i): opt for i, opt in enumerate(all_options)}
        
        # Find correct option key
        correct_key = [k for k, v in options.items() if v == correct_answer][0]
        
        return {
            'options': options,
            'correct_option': correct_key,
            'correct_answer': correct_answer
        }
    
    def _generate_numeric_distractors(self, correct, difficulty):
        """Generate numeric distractors based on common calculation errors."""
        distractors = []
        
        if difficulty == "Easy":
            # Simple arithmetic errors
            distractors.append(round(correct * 0.5, 2))  # Factor error
            distractors.append(round(correct + 5, 2))    # Addition error
            distractors.append(round(correct * 2, 2))    # Doubling error
        
        elif difficulty == "Medium":
            # Conceptual and sign errors
            distractors.append(round(correct * 0.8, 2))  # Partial calculation
            distractors.append(round(abs(correct) if correct < 0 else -correct, 2))  # Sign error
            distractors.append(round(correct * 1.2, 2))  # Overcounting
        
        else:  # Hard
            # Sophisticated errors (missing terms, integration errors)
            distractors.append(round(correct - correct * 0.15, 2))  # Missing initial condition
            distractors.append(round(correct + correct * 0.15, 2))  # Integration constant error
            distractors.append(round(correct * 0.9, 2))             # Coefficient error
        
        return distractors
    
    def _generate_conceptual_distractors(self, correct, difficulty):
        """Generate conceptual distractors for non-numeric answers."""
        # Placeholder implementation
        return [
            f"Incorrect interpretation A",
            f"Incorrect interpretation B",
            f"Incorrect interpretation C"
        ]