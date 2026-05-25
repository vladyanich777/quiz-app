"""
Интеграционные тесты для QuizManager
"""

import pytest
import sys
import os
import json
import tempfile
import shutil

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from quiz_manager import QuizManager
from questions import MultipleChoice, TrueFalse, Quiz


class TestQuizManager:
    """Тесты для класса QuizManager"""
    
    def setup_method(self):
        """Подготовка временной директории для тестов"""
        self.temp_dir = tempfile.mkdtemp()
        self.test_file = os.path.join(self.temp_dir, "test_quizzes.json")
        self.manager = QuizManager(self.test_file)
    
    def teardown_method(self):
        """Очистка после тестов"""
        shutil.rmtree(self.temp_dir)
    
    def test_create_quiz(self):
        """UT-08: Создание новой викторины"""
        # Act
        result = self.manager.create_quiz("Моя викторина", "Описание")
        # Assert
        assert result is True
        assert "Моя викторина" in self.manager.quizzes
    
    def test_create_duplicate_quiz(self):
        """Создание викторины с существующим названием"""
        # Arrange
        self.manager.create_quiz("Викторина", "Описание")
        # Act
        result = self.manager.create_quiz("Викторина", "Другое описание")
        # Assert
        assert result is False
    
    def test_get_quiz(self):
        """UT-09: Получение викторины по названию"""
        # Arrange
        self.manager.create_quiz("Моя викторина", "Описание")
        # Act
        quiz = self.manager.get_quiz("Моя викторина")
        # Assert
        assert quiz is not None
        assert quiz.title == "Моя викторина"
    
    def test_get_nonexistent_quiz(self):
        """NG-02: Получение несуществующей викторины"""
        # Act
        quiz = self.manager.get_quiz("Несуществующая")
        # Assert
        assert quiz is None
    
    def test_delete_quiz(self):
        """Удаление викторины"""
        # Arrange
        self.manager.create_quiz("Для удаления", "Описание")
        # Act
        result = self.manager.delete_quiz("Для удаления")
        # Assert
        assert result is True
        assert "Для удаления" not in self.manager.quizzes
    
    def test_save_and_load_quiz(self):
        """IT-01: Сохранение и загрузка викторины из JSON"""
        # Arrange
        self.manager.create_quiz("Тестовая", "Для сохранения")
        quiz = self.manager.get_quiz("Тестовая")
        q = MultipleChoice("Вопрос", ["A", "B"], "A", 10)
        quiz.add_question(q)
        
        # Act
        self.manager.save_to_file()
        new_manager = QuizManager(self.test_file)
        new_manager.load_from_file()
        
        # Assert
        assert "Тестовая" in new_manager.quizzes
        loaded_quiz = new_manager.get_quiz("Тестовая")
        assert len(loaded_quiz.questions) == 1
    
    def test_save_result(self):
        """IT-03: Сохранение результата прохождения"""
        # Arrange
        self.manager.create_quiz("Тест", "Описание")
        
        # Act
        self.manager.save_result("Тест", 8, 10)
        self.manager.save_result("Тест", 15, 20)
        
        # Assert
        results = self.manager.get_all_results()
        assert "Тест" in results
        assert len(results["Тест"]) == 2
        assert results["Тест"][0]["score"] == 8
        assert results["Тест"][1]["score"] == 15
    
    def test_get_all_quizzes_returns_dict(self):
        """Получение всех викторин"""
        # Arrange
        self.manager.create_quiz("Викторина 1")
        self.manager.create_quiz("Викторина 2")
        # Act
        quizzes = self.manager.get_all_quizzes()
        # Assert
        assert len(quizzes) == 2
        assert "Викторина 1" in quizzes
        assert "Викторина 2" in quizzes