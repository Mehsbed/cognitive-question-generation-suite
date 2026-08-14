import ollama

class LLMInterface:
    """
    Interface for LLM interactions using Ollama with GPT-OSS:20b.
    Enhanced with difficulty calibration and optimized parameters.
    """
    
    def __init__(self, model="gpt-oss:20b"):
        self.model = model
        self.mock_mode = False
    
    def get_reasoning_trace(self, question):
        """
        Get step-by-step reasoning for solving the question.
        Optimized for GPT-OSS:20b with lower temperature for structured reasoning.
        """
        try:
            prompt = f"""Solve this question step-by-step. Number each step clearly as "Step 1:", "Step 2:", etc.

Question: {question}

Provide a detailed step-by-step solution."""

            response = ollama.chat(
                model=self.model,
                messages=[
                    {
                        'role': 'user',
                        'content': prompt
                    }
                ],
                options={
                    'temperature': 0.5,  # Lower for more structured reasoning
                    'num_predict': 500   # Optimized for GPT-OSS:20b
                }
            )
            
            return response['message']['content']
        
        except Exception as e:
            print(f"LLM Error in reasoning trace: {e}")
            return """
            Step 1: Identify given information
            Step 2: Apply relevant formula
            Step 3: Calculate result
            """
    
    def generate_question(self, subject, topic, class_level, difficulty, question_type="MCQ"):
        """
        Generate a complete question using LLM with proper difficulty calibration.
        Optimized parameters for GPT-OSS:20b.
        """
        try:
            # Detailed difficulty guidelines
            difficulty_guidelines = {
                'Easy': {
                    'description': 'Basic recall, direct formula application, 1-2 steps',
                    'concepts': '1 concept only',
                    'cognitive': 'Remember or Apply level (Bloom)',
                    'time': 'Solvable in 1-2 minutes',
                    'examples': 'Direct substitution, single formula, basic calculation'
                },
                'Medium': {
                    'description': 'Conceptual understanding, 3-4 steps, multiple formulas',
                    'concepts': '2-3 related concepts',
                    'cognitive': 'Understand or Analyze level (Bloom)',
                    'time': 'Solvable in 3-4 minutes',
                    'examples': 'Multiple step calculation, concept integration, formula derivation'
                },
                'Hard': {
                    'description': 'Complex reasoning, 5+ steps, deep understanding',
                    'concepts': '3+ concepts integrated',
                    'cognitive': 'Analyze, Evaluate or Create level (Bloom)',
                    'time': 'Solvable in 5-6 minutes',
                    'examples': 'Multi-concept integration, proof/derivation, complex problem-solving'
                }
            }
            
            guide = difficulty_guidelines.get(difficulty, difficulty_guidelines['Medium'])
            
            if question_type.upper() == "MCQ":
                prompt = f"""You are an expert Indian school examination question setter. Generate ONE {difficulty} difficulty multiple-choice question for Class {class_level} {subject} on {topic}.

STRICT DIFFICULTY REQUIREMENTS for {difficulty}:
- Complexity: {guide['description']}
- Concepts: {guide['concepts']}
- Cognitive Level: {guide['cognitive']}
- Solution Time: {guide['time']}
- Examples: {guide['examples']}

IMPORTANT DIFFICULTY CALIBRATION:
{"FOR EASY: Use direct formulas, simple numbers, one-step problems. Example: 'Find velocity using v=u+at with given values'" if difficulty == 'Easy' else ""}
{"FOR MEDIUM: Require 2-3 formulas, intermediate calculations, concept connections. Example: 'Find displacement when acceleration varies with time'" if difficulty == 'Medium' else ""}
{"FOR HARD: Demand integration of multiple concepts, derivations, complex reasoning. Example: 'Derive equation using calculus, then apply with constraints'" if difficulty == 'Hard' else ""}

MCQ Requirements:
1. Create ONE complete question with specific numerical values
2. Provide exactly 4 options (A, B, C, D)
3. Wrong options must be based on common errors appropriate to difficulty level
4. Ensure the question truly matches {difficulty} difficulty

Format EXACTLY as:
QUESTION: [complete question with all values]
A) [option A]
B) [option B]
C) [option C]
D) [option D]
CORRECT: [A/B/C/D]
ANSWER_VALUE: [numerical/text value]
CONCEPTS: [1-3 concepts, comma-separated]
STEPS: [number 1-6]"""

            else:  # SUBJECTIVE
                prompt = f"""You are an expert Indian school examination question setter. Generate ONE {difficulty} difficulty subjective question for Class {class_level} {subject} on {topic}.

STRICT DIFFICULTY REQUIREMENTS for {difficulty}:
- Complexity: {guide['description']}
- Concepts: {guide['concepts']}
- Cognitive Level: {guide['cognitive']}
- Solution Time: {guide['time']}
- Examples: {guide['examples']}

IMPORTANT DIFFICULTY CALIBRATION:
{"FOR EASY: Ask for direct application, simple derivation, basic explanation. 2-3 marks question." if difficulty == 'Easy' else ""}
{"FOR MEDIUM: Require multi-step solution, moderate derivation, conceptual explanation. 4-5 marks question." if difficulty == 'Medium' else ""}
{"FOR HARD: Demand proof/complex derivation, deep analysis, multi-concept integration. 6+ marks question." if difficulty == 'Hard' else ""}

Requirements:
1. Create ONE complete question requiring detailed working
2. Question should genuinely require {guide['description']}
3. Provide comprehensive answer

Format EXACTLY as:
QUESTION: [complete question]
ANSWER: [detailed answer with working]
CONCEPTS: [1-3 concepts, comma-separated]
STEPS: [number 1-6]"""

            response = ollama.chat(
                model=self.model,
                messages=[
                    {
                        'role': 'system',
                        'content': 'You are an expert question paper setter for CBSE/ICSE examinations. You understand difficulty levels precisely and generate curriculum-aligned questions.'
                    },
                    {
                        'role': 'user',
                        'content': prompt
                    }
                ],
                options={
                    'temperature': 0.7,  # Optimized for GPT-OSS:20b - balance between creativity and consistency
                    'num_predict': 700,  # Optimized token limit for GPT-OSS:20b
                    'top_p': 0.9,        # Nucleus sampling for better quality
                    'top_k': 40          # Top-k sampling to reduce randomness
                }
            )
            
            llm_output = response['message']['content']
            
            return self._parse_generated_question(llm_output, question_type)
        
        except Exception as e:
            print(f"LLM Generation Error: {e}")
            return None
    
    def _parse_generated_question(self, llm_response, question_type):
        """Parse LLM response into structured format."""
        lines = llm_response.strip().split('\n')
        result = {}
        current_key = None
        
        for line in lines:
            line = line.strip()
            
            if line.startswith('QUESTION:'):
                current_key = 'question'
                result['question'] = line.replace('QUESTION:', '').strip()
            elif line.startswith('A)'):
                result['option_A'] = line.replace('A)', '').strip()
            elif line.startswith('B)'):
                result['option_B'] = line.replace('B)', '').strip()
            elif line.startswith('C)'):
                result['option_C'] = line.replace('C)', '').strip()
            elif line.startswith('D)'):
                result['option_D'] = line.replace('D)', '').strip()
            elif line.startswith('CORRECT:'):
                result['correct_option'] = line.replace('CORRECT:', '').strip().upper()[0]
            elif line.startswith('ANSWER_VALUE:'):
                result['answer'] = line.replace('ANSWER_VALUE:', '').strip()
            elif line.startswith('ANSWER:'):
                current_key = 'answer'
                result['answer'] = line.replace('ANSWER:', '').strip()
            elif line.startswith('CONCEPTS:'):
                concepts_str = line.replace('CONCEPTS:', '').strip()
                result['concepts'] = [c.strip() for c in concepts_str.split(',')][:3]
            elif line.startswith('STEPS:'):
                try:
                    steps_str = line.replace('STEPS:', '').strip()
                    import re
                    numbers = re.findall(r'\d+', steps_str)
                    result['steps'] = int(numbers[0]) if numbers else 3
                except:
                    result['steps'] = 3
            elif current_key in ['question', 'answer'] and line and not any(line.startswith(prefix) for prefix in ['A)', 'B)', 'C)', 'D)', 'CORRECT:', 'ANSWER_VALUE:', 'ANSWER:', 'CONCEPTS:', 'STEPS:']):
                # Continue multi-line content
                result[current_key] += ' ' + line
        
        # Validation
        if 'question' not in result or not result['question']:
            return None
        
        if question_type.upper() == "MCQ":
            if not all(key in result for key in ['option_A', 'option_B', 'option_C', 'option_D']):
                return None
        
        return result
    
    def analyze_distractors(self, question, options, correct_option):
        """
        Analyze why each wrong option is incorrect.
        Optimized for GPT-OSS:20b with focused analysis.
        """
        try:
            options_text = '\n'.join([f"{k}) {v}" for k, v in sorted(options.items())])
            
            prompt = f"""For this question:

{question}

Options:
{options_text}

Correct answer: {correct_option}

Briefly explain why each WRONG option is incorrect (1 sentence each)."""

            response = ollama.chat(
                model=self.model,
                messages=[{'role': 'user', 'content': prompt}],
                options={
                    'temperature': 0.3,  # Low temperature for analytical accuracy
                    'num_predict': 300   # Optimized for GPT-OSS:20b
                }
            )
            
            return response['message']['content']
        
        except Exception as e:
            return "Unable to analyze distractors"