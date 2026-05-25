import streamlit as st
from quiz_manager import QuizManager
from questions import MultipleChoice, TrueFalse

# Настройка страницы
st.set_page_config(
    page_title="Викторина",
    page_icon="📚",
    layout="wide"
)

# Заголовок приложения
st.title("📚 Приложение для викторин")
st.markdown("---")

# Инициализация менеджера
if 'quiz_manager' not in st.session_state:
    st.session_state.quiz_manager = QuizManager()
    st.session_state.quiz_manager.load_from_file()

manager = st.session_state.quiz_manager

# Боковое меню
with st.sidebar:
    st.header("📌 Меню")
    page = st.radio(
        "Выберите действие:",
        ["🏠 Главная", "➕ Создать викторину", "✏️ Редактировать", "🎮 Пройти викторину", "📊 Результаты"]
    )

# Страница "Главная"
if page == "🏠 Главная":
    st.header("🏠 Добро пожаловать в приложение для викторин!")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("➕ Создавайте")
        st.write("Создавайте свои викторины с разными типами вопросов")
    
    with col2:
        st.subheader("🎮 Проходите")
        st.write("Отвечайте на вопросы и набирайте баллы")
    
    with col3:
        st.subheader("📊 Отслеживайте")
        st.write("Смотрите свои результаты и прогресс")
    
    st.markdown("---")
    
    # Показать существующие викторины
    st.subheader("📚 Доступные викторины")
    quizzes = manager.get_all_quizzes()
    
    if quizzes:
        for title in quizzes:
            st.write(f"- {title}")
    else:
        st.info("Пока нет созданных викторин. Создайте первую!")

# Страница "Создать викторину"
elif page == "➕ Создать викторину":
    st.header("➕ Создание новой викторины")
    
    with st.form("create_quiz_form"):
        quiz_title = st.text_input("Название викторины")
        quiz_description = st.text_area("Описание")
        
        submitted = st.form_submit_button("Создать викторину")
        
        if submitted and quiz_title:
            manager.create_quiz(quiz_title, quiz_description)
            st.success(f"✅ Викторина '{quiz_title}' создана!")
            st.rerun()
        elif submitted:
            st.error("Введите название викторины")

# Страница "Редактировать"
elif page == "✏️ Редактировать":
    st.header("✏️ Редактирование викторины")
    
    quizzes = manager.get_all_quizzes()
    
    if not quizzes:
        st.warning("Нет созданных викторин. Сначала создайте викторину!")
    else:
        selected_quiz = st.selectbox("Выберите викторину для редактирования:", list(quizzes.keys()))
        
        if selected_quiz:
            quiz = manager.get_quiz(selected_quiz)
            
            st.subheader(f"Редактирование: {selected_quiz}")
            
            # Добавление вопроса
            with st.expander("➕ Добавить вопрос"):
                question_type = st.radio("Тип вопроса:", ["Множественный выбор", "Истина/Ложь"])
                
                if question_type == "Множественный выбор":
                    question_text = st.text_input("Текст вопроса")
                    options = []
                    
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        opt1 = st.text_input("Вариант 1", key="opt1")
                    with col2:
                        opt2 = st.text_input("Вариант 2", key="opt2")
                    with col3:
                        opt3 = st.text_input("Вариант 3", key="opt3")
                    with col4:
                        opt4 = st.text_input("Вариант 4", key="opt4")
                    
                    options = [opt for opt in [opt1, opt2, opt3, opt4] if opt]
                    
                    correct_answer = st.text_input("Правильный ответ (введите текст варианта)")
                    points = st.number_input("Баллы за вопрос", min_value=1, value=1)
                    
                    if st.button("Добавить вопрос"):
                        if question_text and options and correct_answer:
                            question = MultipleChoice(question_text, options, correct_answer, points)
                            quiz.add_question(question)
                            manager.save_to_file()
                            st.success("✅ Вопрос добавлен!")
                            st.rerun()
                        else:
                            st.error("Заполните все поля")
                
                else:  # Истина/Ложь
                    question_text = st.text_input("Текст вопроса")
                    is_true = st.radio("Это утверждение:", ["Истина", "Ложь"])
                    points = st.number_input("Баллы за вопрос", min_value=1, value=1)
                    
                    if st.button("Добавить вопрос"):
                        if question_text:
                            correct_value = (is_true == "Истина")
                            question = TrueFalse(question_text, correct_value, points)
                            quiz.add_question(question)
                            manager.save_to_file()
                            st.success("✅ Вопрос добавлен!")
                            st.rerun()
                        else:
                            st.error("Введите текст вопроса")
            
            # Список вопросов
            st.subheader("📋 Существующие вопросы")
            if quiz.questions:
                for idx, q in enumerate(quiz.questions):
                    with st.container():
                        col1, col2 = st.columns([4, 1])
                        with col1:
                            st.write(f"{idx+1}. {q.text}")
                        with col2:
                            if st.button("🗑️", key=f"del_{idx}"):
                                quiz.remove_question(idx)
                                manager.save_to_file()
                                st.rerun()
            else:
                st.info("Пока нет вопросов. Добавьте первый!")

# Страница "Пройти викторину"
elif page == "🎮 Пройти викторину":
    st.header("🎮 Прохождение викторины")
    
    quizzes = manager.get_all_quizzes()
    
    if not quizzes:
        st.warning("Нет созданных викторин")
    else:
        selected_quiz = st.selectbox("Выберите викторину:", list(quizzes.keys()))
        
        if selected_quiz:
            quiz = manager.get_quiz(selected_quiz)
            
            if not quiz.questions:
                st.warning("В этой викторине нет вопросов. Добавьте вопросы в режиме редактирования!")
            else:
                if 'quiz_started' not in st.session_state:
                    st.session_state.quiz_started = False
                    st.session_state.current_question = 0
                    st.session_state.user_answers = []
                
                if not st.session_state.quiz_started:
                    col1, col2 = st.columns(2)
                    with col1:
                        st.write(f"**Название:** {quiz.title}")
                    with col2:
                        st.write(f"**Количество вопросов:** {len(quiz.questions)}")
                    
                    if st.button("🚀 Начать викторину"):
                        st.session_state.quiz_started = True
                        st.session_state.current_question = 0
                        st.session_state.user_answers = []
                        st.rerun()
                
                else:
                    current_idx = st.session_state.current_question
                    
                    if current_idx < len(quiz.questions):
                        question = quiz.questions[current_idx]
                        
                        st.progress((current_idx + 1) / len(quiz.questions))
                        st.write(f"**Вопрос {current_idx + 1} из {len(quiz.questions)}**")
                        
                        # Отображение вопроса в зависимости от типа
                        if isinstance(question, MultipleChoice):
                            answer = st.radio(
                                question.text,
                                question.options,
                                key=f"q_{current_idx}"
                            )
                        else:  # TrueFalse
                            answer = st.radio(
                                question.text,
                                ["Истина", "Ложь"],
                                key=f"q_{current_idx}"
                            )
                            answer = (answer == "Истина")
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            if st.button("⏩ Следующий вопрос"):
                                st.session_state.user_answers.append(answer)
                                st.session_state.current_question += 1
                                st.rerun()
                    else:
                        # Викторина завершена
                        st.balloons()
                        st.success("🎉 Викторина завершена!")
                        
                        # Подсчёт результатов
                        total_score = 0
                        max_score = 0
                        results = []
                        
                        for i, (question, answer) in enumerate(zip(quiz.questions, st.session_state.user_answers)):
                            is_correct = question.check_answer(answer)
                            if is_correct:
                                total_score += question.points
                            max_score += question.points
                            results.append({
                                'question': question.text,
                                'user_answer': str(answer),
                                'correct': is_correct,
                                'points': question.points if is_correct else 0
                            })
                        
                        st.subheader(f"📊 Ваш результат: {total_score} из {max_score} баллов")
                        st.write(f"**Процент правильных ответов:** {round(total_score/max_score*100, 1)}%")
                        
                        # Сохраняем результат
                        manager.save_result(selected_quiz, total_score, max_score)
                        
                        with st.expander("Подробные результаты"):
                            for res in results:
                                if res['correct']:
                                    st.write(f"✅ {res['question']} (+{res['points']})")
                                else:
                                    st.write(f"❌ {res['question']} (ответ: {res['user_answer']})")
                        
                        if st.button("🔄 Пройти заново"):
                            st.session_state.quiz_started = False
                            st.session_state.current_question = 0
                            st.session_state.user_answers = []
                            st.rerun()

# Страница "Результаты"
elif page == "📊 Результаты":
    st.header("📊 Статистика и результаты")
    
    results = manager.get_all_results()
    
    if not results:
        st.info("Пока нет сохранённых результатов. Пройдите какую-нибудь викторину!")
    else:
        for quiz_title, quiz_results in results.items():
            with st.expander(f"📚 {quiz_title}"):
                for idx, res in enumerate(quiz_results):
                    percentage = round(res['score'] / res['max_score'] * 100, 1)
                    st.write(f"**Попытка {idx+1}:** {res['score']} / {res['max_score']} баллов ({percentage}%)")
                    st.write(f"*Дата: {res['date']}*")
                    st.markdown("---")