from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SajuRequest(BaseModel):
    name: str
    birth_date: str
    birth_time: str
    is_solar: bool

@app.post("/api/fortune")
def get_fortune(data: SajuRequest):
    # 우선은 AI API 연동 전, 서버가 잘 작동하는지 확인하는 테스트용 답변입니다.
    return {
        "saju": {"year": "정해", "month": "갑진", "day": "병자", "time": "무자"},
        "fortune_result": f"반갑소, {data.name} 도령! 아주 귀한 사주를 타고나셨구려. 조만간 대박이 날 징조가 보입니다!"
    }


