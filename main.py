def get_bmi_category(bmi: float) -> str:
    if bmi < 18.5:
        return "Недостаточный вес"
    elif 18.5 <= bmi < 25:
        return "Нормальный вес"
    elif 25 <= bmi < 30:
        return "Избыточный вес"
    else:
        return "Ожирение"


def main() -> None:
    try:
        weight_str = input("Введите вес в килограммах: ")
        height_str = input("Введите рост в метрах: ")

        weight = float(weight_str.replace(",", "."))
        height = float(height_str.replace(",", "."))

        if weight <= 0 or height <= 0:
            print("Вес и рост должны быть положительными числами.")
            return

        bmi = weight / (height ** 2)
        category = get_bmi_category(bmi)

        print(f"Ваш BMI: {bmi:.2f}")
        print(f"Категория: {category}")
    except ValueError:
        print("Ошибка ввода. Пожалуйста, вводите только числа.")


if __name__ == "__main__":
    main()

