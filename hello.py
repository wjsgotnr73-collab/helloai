print("안녕하세요! 파이썬 공부를 시작합니다.")
import random  # 외부에 있는 '무작위' 기능을 가져옵니다.

# 1. 변수 설정: 컴퓨터가 1~100 사이의 숫자를 하나 고릅니다.
secret_number = random.randint(1, 100)
attempts = 0

print("어서오세요! 1부터 100 사이의 숫자를 맞춰보세요.")

# 2. 반복문: 맞출 때까지 계속 물어봅니다.
while True:
    # 3. 입력: 사용자에게 숫자를 입력받습니다.
    guess = int(input("숫자를 입력하세요: "))
    attempts += 1

    # 4. 조건문: 입력한 숫자와 비밀 숫자를 비교합니다.
    if guess < secret_number:
        print("UP! 더 큰 숫자예요.")
    elif guess > secret_number:
        print("DOWN! 더 작은 숫자예요.")
    else:
        print(f"정답입니다! {attempts}번 만에 맞추셨네요! 🎉")
        break # 반복문을 종료합니다.