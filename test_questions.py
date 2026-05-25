"""
Модульные тесты для классов вопросов (questions.py)
"""

import pytest
import sys
import os

# Добавляем корневую папку в путь для импорта
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from questions import MultipleChoice, TrueFalse, Quiz


# ============= ТЕСТЫ ДЛЯ MultipleChoice =============

class TestMultipleChoice:
    """Тесты для класса MultipleChoice (множественный выбор)"""
    
    def setup_method(self):
        """Подготовка данных перед каждым тестом (Arrange)"""
        self.question = MultipleChoice(
            text="Столица Франции?",
            options=["Париж", "Лондон", "Берлин", "Мадрид"],
            correct_answer="Париж",
            points=10
        )
    
    def test_check_answer_correct(self):
        """UT-01: Проверка правильного ответа - должно вернуть True"""
        # Act
        result = self.question.check_answer("Париж")
        # Assert
        assert result is True
    
    def test_check_answer_incorrect(self):
        """UT-02: Проверка неправильного ответа - должно вернуть False"""
        # Act
        result = self.question.check_answer("Лондон")
        # Assert
        assert result is False
    
    def test_check_answer_case_sensitive(self):
        """Проверка учёта регистра"""
        # Act
        result = self.question.check_answer("париж")
        # Assert (регистр должен учитываться)
        assert result is False
    
    def test_to_dict_returns_correct_structure(self):
        """Проверка метода to_dict()"""
        # Act
        result = self.question.to_dict()
        # Assert
        assert result['type'] == 'multiple_choice'
        assert result['text'] == "Столица Франции?"
        assert result['points'] == 10
        assert len(result['options']) == 4


# ============= ТЕСТЫ ДЛЯ TrueFalse =============

class TestTrueFalse:
    """Тесты для класса TrueFalse (Истина/Ложь)"""
    
    def setup_method(self):
        """Подготовка данных перед каждым тестом"""
        self.question = TrueFalse(
            text="Python - это язык программирования?",
            correct_answer=True,
            points=5
        )
    
    def test_check_answer_correct_true(self):
        """UT-03: Правильный ответ True - возвращает True"""
        # Act
        result = self.question.check_answer(True)
        # Assert
        assert result is True
    
    def test_check_answer_incorrect_false(self):
        """UT-04: Неправильный ответ False - возвращает False"""
        # Act
        result = self.question.check_answer(False)
        # Assert
        assert result is False
    
    def test_to_dict_returns_correct_structure(self):
        """Проверка метода to_dict()"""
        # Act
        result = self.question.to_dict()
        # Assert
        assert result['type'] == 'true_false'
        assert result['text'] == "Python - это язык программирования?"
        assert result['correct_answer'] is True
        assert result['points'] == 5


# ============= ТЕСТЫ ДЛЯ Quiz =============

class TestQuiz:
    """Тесты для класса Quiz"""
    
    def setup_method(self):
        """Подготовка данных перед каждым тестом"""
        self.quiz = Quiz("Тестовая викторина", "Описание теста")
        self.q1 = MultipleChoice("Вопрос 1", ["A", "B"], "A", 10)
        self.q2 = TrueFalse("Вопрос 2", True, 5)
    
    def test_add_question(self):
        """UT-05: Добавление вопроса в викторину"""
        # Act
        self.quiz.add_question(self.q1)
        # Assert
        assert len(self.quiz.questions) == 1
        assert self.quiz.questions[0] == self.q1
    
    def test_add_multiple_questions(self):
        """Добавление нескольких вопросов"""
        # Act
        self.quiz.add_question(self.q1)
        self.quiz.add_question(self.q2)
        # Assert
        assert len(self.quiz.questions) == 2
    
    def test_remove_question_valid_index(self):
        """UT-06: Удаление существующего вопроса"""
        # Arrange
        self.quiz.add_question(self.q1)
        # Act
        result = self.quiz.remove_question(0)
        # Assert
        assert result is True
        assert len(self.quiz.questions) == 0
    
    def test_remove_question_invalid_index(self):
        """NG-01: Удаление несуществующего вопроса"""
        # Act
        result = self.quiz.remove_question(99)
        # Assert
        assert result is False
    
    def test_get_total_points(self):
        """UT-07: Подсчёт общей суммы баллов"""
        # Arrange
        self.quiz.add_question(self.q1)  # 10 баллов
        self.quiz.add_question(self.q2)  # 5 баллов
        # Act
        total = self.quiz.get_total_points()
        # Assert
        assert total == 15
    
    def test_get_question_valid_index(self):
        """Получение вопроса по индексу"""
        # Arrange
        self.quiz.add_question(self.q1)
        # Act
        result = self.quiz.get_question(0)
        # Assert
        assert result == self.q1
    
    def test_get_question_invalid_index(self):
        """Получение несуществующего вопроса"""
        # Act
        result = self.quiz.get_question(99)
        # Assert
        assert result is None