
def normalize_score(raw_score, max_score=120):
    """
    Normalize raw score to 0-100 scale.
    
    Args:
        raw_score: Sum of all signal scores
        max_score: Maximum possible score (default 120)
    
    Returns:
        Score on 0-100 scale
    """
    normalized = (raw_score / max_score) * 100
    return min(100, max(0, int(normalized)))


def get_difficulty_label(score):
    """
    Convert numerical score to difficulty label.
    
    UPDATED THRESHOLDS (based on DOK integration):
    - 0-38: Easy (DOK 1-2 dominant, basic recall/application)
    - 39-68: Medium (DOK 2-3 mix, skills with reasoning)
    - 69-100: Hard (DOK 3-4 dominant, strategic/extended thinking)
    
    Previous thresholds (0-35, 36-65, 66-100) adjusted slightly
    to better align with DOK levels and CBSE distributions.
    
    Args:
        score: Normalized score (0-100)
    
    Returns:
        Difficulty label string
    """
    if score <= 38:
        return "EASY"
    elif score <= 68:
        return "MEDIUM"
    else:
        return "HARD"


def calculate_weighted_score(signals, weights=None):
    """
    Calculate weighted difficulty score.
    
    Optional: Use custom weights for different exam types.
    
    CBSE-aligned weights (example):
    - Concepts: 1.2 (conceptual understanding emphasized)
    - Steps: 1.0 (standard)
    - Bloom: 1.1 (cognitive levels matter)
    - DOK: 1.3 (MOST IMPORTANT - cognitive depth)
    - Language: 0.8 (less critical in CBSE)
    - Time: 1.0 (standard)
    - Distractors: 1.0 (for MCQs)
    
    Args:
        signals: Dictionary of signal scores
        weights: Optional custom weights
    
    Returns:
        Weighted total score
    """
    if weights is None:
        # Default: equal weighting
        weights = {key: 1.0 for key in signals}
    
    total = sum(signals[key]['score'] * weights.get(key, 1.0) 
                for key in signals)
    
    return total


def get_cbse_weights():
    """
    Get CBSE-aligned weights emphasizing DOK and conceptual understanding.
    
    Returns:
        Dictionary of weights for each signal
    """
    return {
        'Concepts': 1.2,      # Conceptual understanding
        'Steps': 1.0,         # Standard
        'Bloom': 1.1,         # Cognitive levels
        'DOK': 1.3,           # Cognitive depth (MOST IMPORTANT)
        'Language': 0.8,      # Less critical
        'Time': 1.0,          # Standard
        'Distractors': 1.0    # For MCQs
    }


def get_jee_weights():
    """
    Get JEE-aligned weights emphasizing steps and time pressure.
    
    Returns:
        Dictionary of weights for each signal
    """
    return {
        'Concepts': 1.3,      # Multi-concept integration
        'Steps': 1.4,         # Complex problem-solving (MOST IMPORTANT)
        'Bloom': 1.2,         # High cognitive demand
        'DOK': 1.2,           # Strategic thinking
        'Language': 0.7,      # Less critical
        'Time': 1.3,          # Time pressure important
        'Distractors': 1.2    # Tricky options
    }