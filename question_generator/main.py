
from generator.question_generator import QuestionGenerator
from analyzer.difficulty_engine import DifficultyEngine
import time


def generate_batch_questions():
    """Generate batch of 25 questions with enhanced DOK analysis."""
    print("=" * 80)
    print("Question Generation + Difficulty Analysis System")
    print("Enhanced with Webb's Depth of Knowledge (DOK) Framework")
    print("=" * 80)
    print()
    
    # Initialize systems
    generator = QuestionGenerator()
    analyzer = DifficultyEngine()
    
    # Get user input
    print("Enter generation parameters:")
    class_level = input("Class (9/10/11/12): ").strip()
    subject = input("Subject (Physics/Mathematics): ").strip().title()
    topic = input("Topic (e.g., Kinematics, Newton'S Laws, Algebra, Calculus): ").strip().title()
    target_difficulty = input("Target Difficulty (Easy/Medium/Hard): ").strip().title()
    
    # Validate inputs
    if target_difficulty not in ['Easy', 'Medium', 'Hard']:
        print(f"Invalid difficulty '{target_difficulty}'. Using 'Medium' as default.")
        target_difficulty = 'Medium'
    
    print(f"\n{'='*80}")
    print(f"Generating 25 questions for Class {class_level} {subject} - {topic}")
    print(f"Target Difficulty: {target_difficulty}")
    print(f"{'='*80}\n")
    
    results = []
    question_types = ['MCQ', 'MCQ', 'MCQ', 'Subjective']  # 75% MCQ, 25% Subjective
    
    # Generate 25 questions
    for i in range(25):
        question_num = i + 1
        question_type = question_types[i % len(question_types)]
        
        print(f"\n[{question_num}/25] Generating {question_type} question...")
        
        try:
            # Generate question
            question_data = generator.generate_question(
                class_level=class_level,
                subject=subject,
                topic=topic,
                target_difficulty=target_difficulty,
                question_type=question_type
            )
            
            # Analyze difficulty
            analysis_result = analyzer.analyze(question_data)
            
            # Store result
            result = {
                'number': question_num,
                'type': question_type,
                'question': question_data['question'],
                'correct_answer': question_data.get('correct_answer', 'N/A'),
                'target_difficulty': target_difficulty,
                'analyzed_difficulty': analysis_result['difficulty_label'],
                'score': analysis_result['total_score'],
                'match': analysis_result['difficulty_label'] == target_difficulty.upper(),
                'signals': analysis_result['signals'],
                'dok_insights': analysis_result.get('dok_insights', {})
            }
            
            if question_type == 'MCQ' and question_data.get('options'):
                result['options'] = question_data['options']
                result['correct_option'] = question_data.get('correct_option')
            
            results.append(result)
            
            # Display progress with DOK level
            match_icon = "✓" if result['match'] else "✗"
            dok_level = result['signals']['DOK']['level']
            print(f"   {match_icon} Generated | Target: {target_difficulty} | "
                  f"Analyzed: {result['analyzed_difficulty']} | "
                  f"Score: {result['score']}/100 | DOK: {dok_level}")
            
        except Exception as e:
            print(f"   ✗ Error generating question {question_num}: {e}")
            continue
        
        # Small delay
        time.sleep(0.5)
    
    # Display results
    display_results(results, class_level, subject, topic, target_difficulty)
    
    # Save results
    save_option = input("\nSave results to file? (yes/no) [default: yes]: ").strip().lower()
    if save_option in ['', 'yes', 'y']:
        save_results_to_file(results, class_level, subject, topic, target_difficulty)


def display_results(results, class_level, subject, topic, target_difficulty):
    """Display all generated questions with DOK analysis."""
    
    print("\n" + "=" * 80)
    print("GENERATION COMPLETE - DETAILED ANALYSIS")
    print("=" * 80)
    
    # Calculate statistics
    total = len(results)
    matches = sum(1 for r in results if r['match'])
    match_rate = (matches / total * 100) if total > 0 else 0
    avg_score = sum(r['score'] for r in results) / total if total > 0 else 0
    
    mcq_count = sum(1 for r in results if r['type'] == 'MCQ')
    subj_count = sum(1 for r in results if r['type'] == 'Subjective')
    
    print(f"\n📊 OVERALL STATISTICS:")
    print(f"  Total Questions Generated: {total}")
    print(f"  MCQ Questions: {mcq_count}")
    print(f"  Subjective Questions: {subj_count}")
    print(f"  Target Difficulty: {target_difficulty}")
    print(f"  Accuracy: {matches}/{total} ({match_rate:.1f}%)")
    print(f"  Average Score: {avg_score:.1f}/100")
    
    # Difficulty distribution
    easy_count = sum(1 for r in results if r['analyzed_difficulty'] == 'EASY')
    medium_count = sum(1 for r in results if r['analyzed_difficulty'] == 'MEDIUM')
    hard_count = sum(1 for r in results if r['analyzed_difficulty'] == 'HARD')
    
    print(f"\n📈 DIFFICULTY DISTRIBUTION:")
    print(f"  Easy: {easy_count} ({easy_count/total*100:.1f}%)")
    print(f"  Medium: {medium_count} ({medium_count/total*100:.1f}%)")
    print(f"  Hard: {hard_count} ({hard_count/total*100:.1f}%)")
    
    # DOK distribution (NEW)
    dok1_count = sum(1 for r in results if r['signals']['DOK']['level'] == 1)
    dok2_count = sum(1 for r in results if r['signals']['DOK']['level'] == 2)
    dok3_count = sum(1 for r in results if r['signals']['DOK']['level'] == 3)
    dok4_count = sum(1 for r in results if r['signals']['DOK']['level'] == 4)
    
    print(f"\n🧠 DOK (DEPTH OF KNOWLEDGE) DISTRIBUTION:")
    print(f"  DOK 1 (Recall): {dok1_count} ({dok1_count/total*100:.1f}%)")
    print(f"  DOK 2 (Skills/Concepts): {dok2_count} ({dok2_count/total*100:.1f}%)")
    print(f"  DOK 3 (Strategic Thinking): {dok3_count} ({dok3_count/total*100:.1f}%)")
    print(f"  DOK 4 (Extended Thinking): {dok4_count} ({dok4_count/total*100:.1f}%)")
    
    # CBSE alignment check (NEW)
    print(f"\n✅ CBSE ALIGNMENT CHECK:")
    cbse_dok1_range = (30, 40)
    cbse_dok2_range = (30, 40)
    cbse_dok3_range = (20, 30)
    
    dok1_pct = dok1_count/total*100
    dok2_pct = dok2_count/total*100
    dok3_pct = dok3_count/total*100
    
    dok1_status = "✓" if cbse_dok1_range[0] <= dok1_pct <= cbse_dok1_range[1] else "⚠"
    dok2_status = "✓" if cbse_dok2_range[0] <= dok2_pct <= cbse_dok2_range[1] else "⚠"
    dok3_status = "✓" if cbse_dok3_range[0] <= dok3_pct <= cbse_dok3_range[1] else "⚠"
    
    print(f"  DOK 1: {dok1_status} {dok1_pct:.1f}% (CBSE target: 30-40%)")
    print(f"  DOK 2: {dok2_status} {dok2_pct:.1f}% (CBSE target: 30-40%)")
    print(f"  DOK 3: {dok3_status} {dok3_pct:.1f}% (CBSE target: 20-30%)")
    
    # Display all questions
    print("\n" + "=" * 80)
    print("ALL GENERATED QUESTIONS WITH DOK ANALYSIS")
    print("=" * 80)
    
    for result in results:
        print(f"\n{'='*80}")
        print(f"Question {result['number']} | Type: {result['type']}")
        match_status = "✓ MATCH" if result['match'] else "✗ MISMATCH"
        print(f"Target: {result['target_difficulty']} | Analyzed: {result['analyzed_difficulty']} | {match_status}")
        print(f"Score: {result['score']}/100")
        
        # DOK insights
        dok_level = result['signals']['DOK']['level']
        dok_desc = result['signals']['DOK']['description']
        print(f"DOK Level: {dok_level} - {dok_desc}")
        
        if 'dok_insights' in result and result['dok_insights']:
            print(f"Cognitive Depth: {result['dok_insights'].get('cognitive_depth', 'N/A')}")
        
        print(f"{'='*80}")
        
        print(f"\n{result['question']}\n")
        
        if result['type'] == 'MCQ' and 'options' in result:
            for opt_key, opt_val in sorted(result['options'].items()):
                marker = " ← CORRECT" if opt_key == result.get('correct_option') else ""
                print(f"{opt_key}) {opt_val}{marker}")
        else:
            print(f"Answer: {result['correct_answer']}")
        
        print(f"\n📊 Difficulty Breakdown:")
        for signal, data in result['signals'].items():
            print(f"  • {signal}: {data['description']} → {data['score']} pts")
        
        # Show DOK reasoning
        if 'reasoning' in result['signals']['DOK']:
            print(f"\n🧠 DOK Reasoning: {result['signals']['DOK']['reasoning']}")
        
        print(f"\n{'-'*80}")


def save_results_to_file(results, class_level, subject, topic, target_difficulty):
    """Save results to file with DOK analysis."""
    import datetime
    
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"questions_class{class_level}_{subject}_{topic}_{target_difficulty}_{timestamp}.txt"
    
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("="*80 + "\n")
            f.write(f"Question Generation Report with DOK Analysis\n")
            f.write(f"Class: {class_level} | Subject: {subject} | Topic: {topic}\n")
            f.write(f"Target Difficulty: {target_difficulty}\n")
            f.write(f"Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("="*80 + "\n\n")
            
            # Statistics
            total = len(results)
            matches = sum(1 for r in results if r['match'])
            match_rate = (matches / total * 100) if total > 0 else 0
            avg_score = sum(r['score'] for r in results) / total if total > 0 else 0
            
            f.write(f"Statistics:\n")
            f.write(f"  Total Questions: {total}\n")
            f.write(f"  Accuracy: {matches}/{total} ({match_rate:.1f}%)\n")
            f.write(f"  Average Score: {avg_score:.1f}/100\n\n")
            
            # DOK distribution
            dok1_count = sum(1 for r in results if r['signals']['DOK']['level'] == 1)
            dok2_count = sum(1 for r in results if r['signals']['DOK']['level'] == 2)
            dok3_count = sum(1 for r in results if r['signals']['DOK']['level'] == 3)
            dok4_count = sum(1 for r in results if r['signals']['DOK']['level'] == 4)
            
            f.write(f"DOK Distribution:\n")
            f.write(f"  DOK 1 (Recall): {dok1_count} ({dok1_count/total*100:.1f}%)\n")
            f.write(f"  DOK 2 (Skills/Concepts): {dok2_count} ({dok2_count/total*100:.1f}%)\n")
            f.write(f"  DOK 3 (Strategic): {dok3_count} ({dok3_count/total*100:.1f}%)\n")
            f.write(f"  DOK 4 (Extended): {dok4_count} ({dok4_count/total*100:.1f}%)\n\n")
            
            # All questions
            for result in results:
                f.write("="*80 + "\n")
                f.write(f"Question {result['number']} | Type: {result['type']}\n")
                f.write(f"Target: {result['target_difficulty']} | Analyzed: {result['analyzed_difficulty']} | Score: {result['score']}/100\n")
                f.write(f"DOK Level: {result['signals']['DOK']['level']} - {result['signals']['DOK']['description']}\n")
                f.write("="*80 + "\n\n")
                
                f.write(f"{result['question']}\n\n")
                
                if result['type'] == 'MCQ' and 'options' in result:
                    for opt_key, opt_val in sorted(result['options'].items()):
                        marker = " ← CORRECT" if opt_key == result.get('correct_option') else ""
                        f.write(f"{opt_key}) {opt_val}{marker}\n")
                else:
                    f.write(f"Answer: {result['correct_answer']}\n")
                
                f.write(f"\nDifficulty Analysis:\n")
                for signal, data in result['signals'].items():
                    f.write(f"  • {signal}: {data['description']} → {data['score']} pts\n")
                
                if 'reasoning' in result['signals']['DOK']:
                    f.write(f"\nDOK Reasoning: {result['signals']['DOK']['reasoning']}\n")
                
                f.write("\n" + "-"*80 + "\n\n")
        
        print(f"\n✓ Results saved to: {filename}")
    
    except Exception as e:
        print(f"\n✗ Error saving file: {e}")


def main():
    """Main entry point."""
    generate_batch_questions()
    
    # Ask if user wants to generate another batch
    print("\n" + "="*80)
    another = input("\nGenerate another batch? (yes/no) [default: no]: ").strip().lower()
    if another in ['yes', 'y']:
        print("\n")
        main()


if __name__ == "__main__":
    main()
