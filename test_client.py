import requests
import json

BASE_URL = "http://localhost:5000"

def test_chat():
    # Тест 1: Корректный запрос
    print("--- Тест 1: Корректный запрос ---")
    payload = {
        "message": "Искусственный интеллект (ИИ) — это область компьютерных наук, которая занимается созданием интеллектуальных машин. ИИ включает в себя машинное обучение, обработку естественного языка, компьютерное зрение и другие технологии. Современные системы ИИ способны решать сложные задачи, такие как распознавание речи, игра в шахматы и вождение автомобилей."
    }
    
    response = requests.post(f"{BASE_URL}/chat", json=payload)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}\n")

    # Тест 2: Повторный запрос (проверка кеша)
    print("--- Тест 2: Повторный запрос (должен быть из кеша) ---")
    response2 = requests.post(f"{BASE_URL}/chat", json=payload)
    print(f"Status: {response2.status_code}")
    print(f"Response: {json.dumps(response2.json(), indent=2, ensure_ascii=False)}\n")

    # Тест 3: Пустое сообщение
    print("--- Тест 3: Пустое сообщение (ошибка валидации) ---")
    response3 = requests.post(f"{BASE_URL}/chat", json={"message": ""})
    print(f"Status: {response3.status_code}")
    print(f"Response: {json.dumps(response3.json(), indent=2, ensure_ascii=False)}\n")

    # Тест 4: Слишком длинное сообщение
    print("--- Тест 4: Слишком длинное сообщение (ошибка валидации) ---")
    response4 = requests.post(f"{BASE_URL}/chat", json={"message": "a" * 10001})
    print(f"Status: {response4.status_code}")
    print(f"Response: {json.dumps(response4.json(), indent=2, ensure_ascii=False)}\n")

    # Тест 5: Health check
    print("--- Тест 5: Health check ---")
    response5 = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response5.status_code}")
    print(f"Response: {json.dumps(response5.json(), indent=2, ensure_ascii=False)}\n")

if __name__ == "__main__":
    test_chat()