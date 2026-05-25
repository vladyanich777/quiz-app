"""
Интеграционные тесты для проверки взаимодействия компонентов
"""

import pytest
import sys
import os
import tempfile
import shutil

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from quiz_manager import QuizManager
from questions import MultipleChoice, TrueFalse, Quiz


class TestIntegration:
    """Интеграционные тесты"""
    
    def setup_method(self):
        self.temp_dir = tempfile.mkdtemp()
        self.test_file = os.path.join(self.temp_dir, "test_quizzes.json")
        self.manager = QuizManager(self.test_file)
    
    def teardown_method(self):
        shutil.rmtree(self.temp_dir)
    
    def test_full_quiz_workflow(self):
        """IT-02: Полный цикл работы с викториной"""
        # 1. Создание викторины
        self.manager.create_quiz("Тестовая викторина", "Описание")
        quiz = self.manager.get_quiz("Тестовая викторина")
        
        # 2. Добавление вопросов разных типов
        q1 = MultipleChoice("2+2=?", ["3", "4", "5"], "4", 10)
        q2 = TrueFalse("Солнце - это звезда", True, 5)
        quiz.add_question(q1)
        quiz.add_question(q2)
        
        # 3. Сохранение
        self.manager.save_to_file()
        
        # 4. Загрузка в новом менеджере
        new_manager = QuizManager(self.test_file)
        loaded_quiz = new_manager.get_quiz("Тестовая викторина")
        
        # 5. Проверка
        assert len(loaded_quiz.questions) == 2
        assert loaded_quiz.questions[0].text == "2+2=?"
        assert loaded_quiz.questions[1].text == "Солнце - это звезда"
        
        # 6. Проверка ответов
        assert loaded_quiz.questions[0].check_answer("4") is True
        assert loaded_quiz.questions[1].check_answer(True) is True
        
        # 7. Сохранение результата
        new_manager.save_result("Тестовая викторина", 15, 15)
        
        # 8. Проверка сохранения результатов
        results = new_manager.get_all_results()
        assert results["Тестовая викторина"][0]["score"] == 15