def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b


def main():
    print("简单命令行计算器")
    print("支持的操作：+ 加，- 减，* 乘，/ 除")
    print("输入 'quit' 退出程序\n")

    while True:
        try:
            user_input = input("请输入表达式（例如：5 + 3）：").strip()
            if user_input.lower() == 'quit':
                print("再见！")
                break

            parts = user_input.split()
            if len(parts) != 3:
                print("错误：请输入正确的格式，例如：5 + 3\n")
                continue

            a = float(parts[0])
            op = parts[1]
            b = float(parts[2])

            if op == '+':
                result = add(a, b)
            elif op == '-':
                result = subtract(a, b)
            elif op == '*':
                result = multiply(a, b)
            elif op == '/':
                result = divide(a, b)
            else:
                print(f"错误：不支持的运算符 '{op}'\n")
                continue

            print(f"结果：{result}\n")

        except ValueError as e:
            print(f"错误：{e}\n")
        except KeyboardInterrupt:
            print("\n再见！")
            break


if __name__ == "__main__":
    main()
