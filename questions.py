from abc import ABC, abstractmethod


class Question(ABC):
    """Абстрактный базовый класс для всех вопросов"""
    
    def __init__(self, text, points=1):
        self.text = text
        self.points = points
    
    @abstractmethod
    def check_answer(self, answer):
        """Проверка правильности ответа"""
        pass
    
    @abstractmethod
    def to_dict(self):
        """Преобразование в словарь для сохранения"""
        pass


class MultipleChoice(Question):
    """Вопрос с множественным выбором"""
    
    def __init__(self, text, options, correct_answer, points=1):
        super().__init__(text, points)
        self.options = options
        self.correct_answer = correct_answer
    
    def check_answer(self, answer):
        """Проверка ответа"""
        return answer == self.correct_answer
    
    def to_dict(self):
        return {
            'type': 'multiple_choice',
            'text': self.text,
            'options': self.options,
            'correct_answer': self.correct_answer,
            'points': self.points
        }


class TrueFalse(Question):
    """Вопрос типа Истина/Ложь"""
    
    def __init__(self, text, correct_answer, points=1):
        super().__init__(text, points)
        self.correct_answer = correct_answer  # True или False
    
    def check_answer(self, answer):
        """Проверка ответа"""
        return answer == self.correct_answer
    
    def to_dict(self):
        return {
            'type': 'true_false',
            'text': self.text,
            'correct_answer': self.correct_answer,
            'points': self.points
        }


class Quiz:
    """Класс, представляющий викторину с набором вопросов"""
    
    def __init__(self, title, description=""):
        self.title = title
        self.description = description
        self.questions = []
    
    def add_question(self, question):
        """Добавление вопроса в викторину"""
        self.questions.append(question)
    
    def remove_question(self, index):
        """Удаление вопроса по индексу"""
        if 0 <= index < len(self.questions):
            self.questions.pop(index)
            return True
        return False
    
    def get_question(self, index):
        """Получение вопроса по индексу"""
        if 0 <= index < len(self.questions):
            return self.questions[index]
        return None
    
    def get_total_points(self):
        """Общая сумма баллов за все вопросы"""
        return sum(q.points for q in self.questions)
    
    def to_dict(self):
        """Преобразование в словарь для сохранения"""
        return {
            'title': self.title,
            'description': self.description,
            'questions': [q.to_dict() for q in self.questions]
        }