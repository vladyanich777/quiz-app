import json
import os
from datetime import datetime
from questions import Quiz, MultipleChoice, TrueFalse


class QuizManager:
    """Класс для управления всеми викторинами"""
    
    def __init__(self, data_file="data/quizzes.json"):
        self.data_file = data_file
        self.quizzes = {}  # словарь {название: объект Quiz}
        self.results = {}  # словарь {название: список результатов}
        self.load_from_file()
    
    def create_quiz(self, title, description=""):
        """Создание новой викторины"""
        if title not in self.quizzes:
            self.quizzes[title] = Quiz(title, description)
            self.save_to_file()
            return True
        return False
    
    def get_quiz(self, title):
        """Получить викторину по названию"""
        return self.quizzes.get(title)
    
    def get_all_quizzes(self):
        """Получить все викторины"""
        return self.quizzes
    
    def delete_quiz(self, title):
        """Удалить викторину"""
        if title in self.quizzes:
            del self.quizzes[title]
            self.save_to_file()
            return True
        return False
    
    def save_result(self, quiz_title, score, max_score):
        """Сохранение результата прохождения"""
        if quiz_title not in self.results:
            self.results[quiz_title] = []
        
        self.results[quiz_title].append({
            'score': score,
            'max_score': max_score,
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        self.save_to_file()
    
    def get_all_results(self):
        """Получить все результаты"""
        return self.results
    
    def save_to_file(self):
        """Сохранение всех данных в JSON файл"""
        # Создаём папку data, если её нет
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        
        # Подготовка данных для сохранения
        data = {
            'quizzes': {},
            'results': self.results
        }
        
        for title, quiz in self.quizzes.items():
            data['quizzes'][title] = quiz.to_dict()
        
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def load_from_file(self):
        """Загрузка данных из JSON файла"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                # Восстановление викторин
                self.quizzes = {}
                for title, quiz_data in data.get('quizzes', {}).items():
                    quiz = Quiz(quiz_data['title'], quiz_data.get('description', ''))
                    
                    for q_data in quiz_data.get('questions', []):
                        if q_data['type'] == 'multiple_choice':
                            question = MultipleChoice(
                                q_data['text'],
                                q_data['options'],
                                q_data['correct_answer'],
                                q_data['points']
                            )
                        elif q_data['type'] == 'true_false':
                            question = TrueFalse(
                                q_data['text'],
                                q_data['correct_answer'],
                                q_data['points']
                            )
                        else:
                            continue
                        quiz.add_question(question)
                    
                    self.quizzes[title] = quiz
                
                # Восстановление результатов
                self.results = data.get('results', {})
                
            except Exception as e:
                print(f"Ошибка загрузки: {e}")
                self.quizzes = {}
                self.results = {}