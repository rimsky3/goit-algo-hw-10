import numpy as np
import scipy.integrate as spi
import matplotlib.pyplot as plt


# Визначення функції
def f(x):
    return x**2


def monte_carlo_integrate(func, a, b, num_points=100_000):
    """Обчислення визначеного інтеграла методом Монте-Карло."""
    # Знаходимо максимальне значення функції на відрізку для визначення верхньої межі Y
    x_vals = np.linspace(a, b, 1000)
    y_max = max(func(x_vals))

    # Генерація випадкових точок x та y
    x_rand = np.random.uniform(a, b, num_points)
    y_rand = np.random.uniform(0, y_max, num_points)

    # Кількість точок, що потрапили під криву
    points_under_curve = np.sum(y_rand <= func(x_rand))

    # Площа прямокутника (охоплюючої області)
    rect_area = (b - a) * y_max

    # Наближена площа під кривою (значення інтеграла)
    integral_value = rect_area * (points_under_curve / num_points)
    return integral_value


if __name__ == "__main__":
    a = 0  # Нижня межа
    b = 2  # Верхня межа
    num_points = 100_000

    # 1. Обчислення методом Монте-Карло
    mc_result = monte_carlo_integrate(f, a, b, num_points)

    # 2. Обчислення аналітичне (за допомогою scipy.integrate.quad)
    quad_result, error = spi.quad(f, a, b)

    print(f"Інтеграл методом Монте-Карло ({num_points} точок): {mc_result:.6f}")
    print(f"Інтеграл функцією quad: {quad_result:.6f} (похибка: {error:.2e})")
    print(f"Абсолютна різниця: {abs(mc_result - quad_result):.6f}")

    # Створення діапазону значень для x
    x = np.linspace(-0.5, 2.5, 400)
    y = f(x)

    # Створення графіка
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(x, y, "r", linewidth=2, label="f(x) = x^2")

    # Заповнення області під кривою
    ix = np.linspace(a, b)
    iy = f(ix)
    ax.fill_between(
        ix, iy, color="gray", alpha=0.3, label="Площа під кривою (Інтеграл)"
    )

    # Налаштування графіка
    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.5])
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.axvline(x=a, color="gray", linestyle="--")
    ax.axvline(x=b, color="gray", linestyle="--")
    ax.set_title(f"Графік інтегрування f(x) = x^2 від {a} до {b}")
    ax.legend()
    plt.grid(True)
    plt.show()
