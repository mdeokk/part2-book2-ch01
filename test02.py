# 실습 :
# 1. join-us.html 파일을 만든다.
# 2. 신상 정보를 입력 받을 수 있도록 form 구현.
# 3. 신상 정보는 성명, 주소, 전화번호, e-mail, 나이, 성별 등.
# 4. main.py에서 데이터를 전송 받아서 터미널에 출력 or 파일 저장.

from fastapi import FastAPI, Form

app = FastAPI()

@app.post("/join")
def join(
    name: str = Form(...),
    address: str = Form(...),
    phone: str = Form(...),
    email: str = Form(...),
    age: int = Form(...),
    gender: str = Form(...)
):
    print("=== 받은 정보 ===")
    print("이름:", name)
    print("주소:", address)
    print("전화번호:", phone)
    print("이메일:", email)
    print("나이:", age)
    print("성별:", gender)

    # 파일 저장
    with open("user_info.txt", "a", encoding="utf-8") as f:
        f.write(f"{name}, {address}, {phone}, {email}, {age}, {gender}\n")

    return {"status": "success", "message": "가입 완료!"}
