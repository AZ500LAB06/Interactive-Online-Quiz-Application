
import datetime
import random
import json
import os

class QuizApp:
    def __init__(self):
        self.questions = [
            {
                "question": "What is the capital of KZN?",
                "options": ["A) kimbali", "B) Bisho", "C) Cape town", "D) Pietermaritzburg"],
                "correct": "C",
                "category": "Geography"
            },
            {               
                "question": "Which programming language is known as the 'language of the web'?",
                "options": ["A) Python", "B) JavaScript", "C) Java", "D) C++"],
                "correct": "B",
                "category": "Programming"
            },
            {
                "question": "What is 15 × 8?",
                "options": ["A) 120", "B) 125", "C) 130", "D) 115"],
                "correct": "A",
                "category": "Math"
            },
            {
                "question": "Who wrote 'Romeo and Juliet'?",
                "options": ["A) Charles Dickens", "B) William Shakespeare", "C) Jane Austen", "D) Mark Twain"],
                "correct": "B",
                "category": "Literature"
            },
            {
                "question": "What is the largest planet in our solar system?",
                "options": ["A) Earth", "B) Mars", "C) Jupiter", "D) Saturn"],
                "correct": "C",
                "category": "Science"
            },
            {
                "question": "In which year did World War II end?",
                "options": ["A) 1944", "B) 1945", "C) 1946", "D) 1947"],
                "correct": "B",
                "category": "History"
            },
            {
                "question": "What does 'HTTP' stand for?",
                "options": ["A) HyperText Transfer Protocol", "B) High Tech Transfer Process", "C) Home Tool Transfer Protocol", "D) HyperText Technical Process"],
                "correct": "A",
                "category": "Technology"
            },
            {
                "question": "Which element has the chemical symbol 'O'?",
                "options": ["A) Gold", "B) Oxygen", "C) Silver", "D) Iron"],
                "correct": "B",
                "category": "Science"
            },
            {
                "question": "What is the result of 2^5?",
                "options": ["A) 16", "B) 25", "C) 32", "D) 10"],
                "correct": "C",
                "category": "Math"
            },
            {
                "question": "Which country is known as the 'Land of the Rising Sun'?",
                "options": ["A) China", "B) South Korea", "C) Thailand", "D) Japan"],
                "correct": "D",
                "category": "Geography"
            }
        ]
        self.user_answers = []
        self.score = 0
        self.total_questions = 0
        
    def display_welcome(self):
        """Display welcome message and app description"""
        print("🧠" + "=" * 50 + "🧠")
        print("    🎯 WELCOME TO THE ONLINE QUIZ APP! 🎯")
        print("=" * 52)
        print("📚 Test your knowledge across multiple categories!")
        print("🏆 Challenge yourself and see how much you know!")
        print("💡 Categories: Geography, Programming, Math, Literature, Science, History, Technology")
        print("=" * 52)
        
    def show_quiz_menu(self):
        """Display main menu options"""
        print("\n📋 QUIZ MENU:")
        print("1. 🎲 Take Random Quiz (5 questions)")
        print("2. 📖 Take Full Quiz (all questions)")
        print("3. 📊 View Previous Results")
        print("4. 🎯 Take Category-Specific Quiz")
        print("5. ❌ Exit")
        
    def get_categories(self):
        """Get unique categories from questions"""
        categories = list(set(q["category"] for q in self.questions))
        return sorted(categories)
        
    def take_random_quiz(self, num_questions=5):
        """Take a quiz with random questions"""
        selected_questions = random.sample(self.questions, min(num_questions, len(self.questions)))
        self.conduct_quiz(selected_questions, "Random Quiz")
        
    def take_full_quiz(self):
        """Take quiz with all questions"""
        self.conduct_quiz(self.questions, "Full Quiz")
        
    def take_category_quiz(self):
        """Take quiz from specific category"""
        categories = self.get_categories()
        print("\n📂 Available Categories:")
        for i, category in enumerate(categories, 1):
            count = sum(1 for q in self.questions if q["category"] == category)
            print(f"{i}. {category} ({count} questions)")
            
        try:
            choice = int(input("\nSelect category (number): ")) - 1
            if 0 <= choice < len(categories):
                selected_category = categories[choice]
                category_questions = [q for q in self.questions if q["category"] == selected_category]
                self.conduct_quiz(category_questions, f"{selected_category} Quiz")
            else:
                print("❌ Invalid category selection!")
        except ValueError:
            print("❌ Please enter a valid number!")
            
    def conduct_quiz(self, questions, quiz_type):
        """Main quiz logic"""
        print(f"\n🚀 Starting {quiz_type}!")
        print(f"📝 You will answer {len(questions)} questions.")
        print("💡 Enter A, B, C, or D for each answer.")
        print("-" * 40)
        
        self.user_answers = []
        self.score = 0
        self.total_questions = len(questions)
        
        for i, question_data in enumerate(questions, 1):
            print(f"\n❓ Question {i}/{len(questions)}")
            print(f"📂 Category: {question_data['category']}")
            print(f"🔍 {question_data['question']}")
            
            for option in question_data['options']:
                print(f"   {option}")
                
            while True:
                answer = input("\n👉 Your answer (A/B/C/D): ").upper().strip()
                if answer in ['A', 'B', 'C', 'D']:
                    break
                print("❌ Please enter A, B, C, or D only!")
                
            is_correct = answer == question_data['correct']
            if is_correct:
                self.score += 1
                print("✅ Correct!")
            else:
                correct_option = next(opt for opt in question_data['options'] if opt.startswith(question_data['correct']))
                print(f"❌ Wrong! Correct answer: {correct_option}")
                
            self.user_answers.append({
                "question": question_data['question'],
                "category": question_data['category'],
                "user_answer": answer,
                "correct_answer": question_data['correct'],
                "is_correct": is_correct
            })
            
            input("Press Enter to continue...")
            
        self.show_results(quiz_type)
        self.save_results(quiz_type)
        
    def show_results(self, quiz_type):
        """Display quiz results"""
        percentage = (self.score / self.total_questions) * 100
        
        print("\n" + "🎉" * 20)
        print(f"    📊 {quiz_type.upper()} RESULTS 📊")
        print("🎉" * 40)
        print(f"✅ Correct Answers: {self.score}")
        print(f"❌ Wrong Answers: {self.total_questions - self.score}")
        print(f"📝 Total Questions: {self.total_questions}")
        print(f"📊 Score: {percentage:.1f}%")
        
        # Performance feedback
        if percentage >= 90:
            print("🏆 EXCELLENT! You're a quiz master!")
        elif percentage >= 70:
            print("👍 GOOD JOB! Well done!")
        elif percentage >= 50:
            print("👌 NOT BAD! Keep studying!")
        else:
            print("📚 KEEP LEARNING! Practice makes perfect!")
            
        print("-" * 40)
        
        # Show detailed results
        show_details = input("📋 View detailed breakdown? (y/n): ").lower().strip()
        if show_details == 'y':
            print("\n📋 DETAILED BREAKDOWN:")
            for i, answer in enumerate(self.user_answers, 1):
                status = "✅" if answer['is_correct'] else "❌"
                print(f"{i}. [{answer['category']}] {status}")
                print(f"   Q: {answer['question']}")
                print(f"   Your answer: {answer['user_answer']} | Correct: {answer['correct_answer']}")
                
    def save_results(self, quiz_type):
        """Save quiz results to file"""
        try:
            result_data = {
                "quiz_type": quiz_type,
                "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "score": self.score,
                "total_questions": self.total_questions,
                "percentage": (self.score / self.total_questions) * 100,
                "answers": self.user_answers
            }
            
            # Load existing results or create new list
            results_file = "quiz_results.json"
            if os.path.exists(results_file):
                with open(results_file, "r") as file:
                    all_results = json.load(file)
            else:
                all_results = []
                
            all_results.append(result_data)
            
            # Save updated results
            with open(results_file, "w") as file:
                json.dump(all_results, file, indent=2)
                
            print("💾 Results saved successfully!")
            
        except Exception as e:
            print(f"❌ Error saving results: {e}")
            
    def view_previous_results(self):
        """Display previous quiz results"""
        try:
            with open("quiz_results.json", "r") as file:
                all_results = json.load(file)
                
            if not all_results:
                print("📭 No previous results found!")
                return
                
            print("\n📊 PREVIOUS QUIZ RESULTS:")
            print("=" * 50)
            # Show last 10 results
            for i, result in enumerate(all_results[-10:], 1):  
                print(f"{i}. {result['quiz_type']} - {result['date']}")
                print(f"   Score: {result['score']}/{result['total_questions']} ({result['percentage']:.1f}%)")
                
            # Show detailed result
            try:
                choice = input("\n🔍 View details for which result? (number, or 'n' to skip): ").strip()
                if choice.isdigit():
                    idx = int(choice) - 1
                    if 0 <= idx < len(all_results[-10:]):
                        result = all_results[-10:][idx]
                        print(f"\n📋 DETAILED RESULT - {result['quiz_type']}")
                        print(f"📅 Date: {result['date']}")
                        print(f"📊 Score: {result['score']}/{result['total_questions']} ({result['percentage']:.1f}%)")
                        print("\nAnswers:")
                        for j, answer in enumerate(result['answers'], 1):
                            status = "✅" if answer['is_correct'] else "❌"
                            print(f"{j}. {status} [{answer['category']}] {answer['user_answer']} (Correct: {answer['correct_answer']})")
            except:
                pass
                
        except FileNotFoundError:
            print("📭 No previous results found!")
        except Exception as e:
            print(f"❌ Error loading results: {e}")
            
    def run(self):
        """Main application loop"""
        self.display_welcome()
        
        while True:
            self.show_quiz_menu()
            
            try:
                choice = input("\n👉 Select an option (1-5): ").strip()
                
                if choice == "1":
                    self.take_random_quiz()
                elif choice == "2":
                    self.take_full_quiz()
                elif choice == "3":
                    self.view_previous_results()
                elif choice == "4":
                    self.take_category_quiz()
                elif choice == "5":
                    print("\n👋 Thanks for using the Online Quiz App!")
                    print("🎓 Keep learning and come back anytime!")
                    break
                else:
                    print("❌ Invalid option! Please select 1-5.")
                    
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye! Thanks for using the Quiz App!")
                break
            except Exception as e:
                print(f"❌ An error occurred: {e}")
                
            input("\nPress Enter to continue...")

def main():
    """Entry point of the application"""
    quiz_app = QuizApp()
    quiz_app.run()

if __name__ == "__main__":
    main()
