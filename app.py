from flask import Flask, request, jsonify
from flask_migrate import Migrate
from database import engine, SessionLocal, Base
import models
from schemas import CategoryCreate, CategoryResponse, QuestionCreate, QuestionResponse

app = Flask(__name__)
migrate = Migrate(app, db=engine, metadata=Base.metadata)

# --- ЭНДПОИНТЫ ДЛЯ КАТЕГОРИЙ ---

@app.route('/categories', methods=['POST'])
def create_category():
    data = request.get_json()
    validated = CategoryCreate(**data)
    with SessionLocal() as session:
        new_cat = models.Category(name=validated.name)
        session.add(new_cat)
        session.commit()
        session.refresh(new_cat)
        return jsonify(CategoryResponse.from_orm(new_cat).dict()), 201

@app.route('/categories', methods=['GET'])
def get_categories():
    with SessionLocal() as session:
        categories = session.query(models.Category).all()
        return jsonify([CategoryResponse.from_orm(c).dict() for c in categories])

@app.route('/categories/<int:id>', methods=['DELETE'])
def delete_category(id):
    with SessionLocal() as session:
        category = session.query(models.Category).get(id)
        if not category:
            return jsonify({"error": "Category not found"}), 404
        session.delete(category)
        session.commit()
        return '', 204

# --- ЭНДПОИНТЫ ДЛЯ ВОПРОСОВ ---

@app.route('/questions', methods=['POST'])
def create_question():
    data = request.get_json()
    # Pydantic проверит, есть ли такая категория и заполнены ли поля
    validated = QuestionCreate(**data)
    with SessionLocal() as session:
        new_q = models.Question(
            text=validated.text,
            answer=validated.answer,
            category_id=validated.category_id
        )
        session.add(new_q)
        session.commit()
        session.refresh(new_q)
        return jsonify(QuestionResponse.from_orm(new_q).dict()), 201

@app.route('/questions', methods=['GET'])
def get_questions():
    with SessionLocal() as session:
        # Получаем вопросы вместе с привязанными категориями
        questions = session.query(models.Question).all()
        return jsonify([QuestionResponse.from_orm(q).dict() for q in questions])

@app.route('/questions/<int:id>', methods=['GET'])
def get_question(id):
    with SessionLocal() as session:
        question = session.query(models.Question).get(id)
        if not question:
            return jsonify({"error": "Question not found"}), 404
        return jsonify(QuestionResponse.from_orm(question).dict())

if __name__ == '__main__':
    app.run(debug=True)