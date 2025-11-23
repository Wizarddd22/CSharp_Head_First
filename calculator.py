def add(x, y):
    """Сложение"""
    return x + y

def subtract(x, y):
    """Вычитание"""
    return x - y

def multiply(x, y):
    """Умножение"""
    return x * y

def divide(x, y):
    """Деление"""
    if y == 0:
        raise ValueError("Деление на ноль невозможно!")
    return x / y

def calculator():
    """Основная функция калькулятора"""
    print("Выберите операцию:")
    print("1. Сложение")
    print("2. Вычитание")
    print("3. Умножение")
    print("4. Деление")
    
    while True:
        try:
            choice = input("Введите номер операции (1/2/3/4): ")
            
            if choice in ['1', '2', '3', '4']:
                num1 = float(input("Введите первое число: "))
                num2 = float(input("Введите второе число: "))
                
                if choice == '1':
                    print(f"{num1} + {num2} = {add(num1, num2)}")
                elif choice == '2':
                    print(f"{num1} - {num2} = {subtract(num1, num2)}")
                elif choice == '3':
                    print(f"{num1} * {num2} = {multiply(num1, num2)}")
                elif choice == '4':
                    try:
                        result = divide(num1, num2)
                        print(f"{num1} / {num2} = {result}")
                    except ValueError as e:
                        print(e)
                
                next_calculation = input("Хотите выполнить еще один расчет? (да/нет): ")
                if next_calculation.lower() != 'да':
                    break
            else:
                print("Неверный ввод. Пожалуйста, введите 1, 2, 3 или 4.")
        
        except ValueError:
            print("Пожалуйста, введите действительное число.")

if __name__ == "__main__":
    calculator()